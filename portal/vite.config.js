import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import fs from 'node:fs';
import path from 'node:path';

// In development the videos are served from ./media-staging at /media, with HTTP
// range support so the player can seek. In production VITE_MEDIA_BASE points at
// the video server instead and this plugin does nothing.
function localMedia() {
  const root = path.resolve('media-staging');
  return {
    name: 'local-media',
    configureServer(server) {
      server.middlewares.use('/media', (req, res, next) => {
        const file = path.join(root, decodeURIComponent(req.url.split('?')[0]));
        if (!file.startsWith(root) || !fs.existsSync(file)) return next();
        const size = fs.statSync(file).size;
        const range = req.headers.range?.match(/bytes=(\d*)-(\d*)/);
        res.setHeader('Accept-Ranges', 'bytes');
        res.setHeader('Content-Type', 'video/mp4');
        if (!range) {
          res.setHeader('Content-Length', size);
          const all = fs.createReadStream(file);
          req.on('close', () => all.destroy());
          return all.pipe(res);
        }
        const start = range[1] ? Number(range[1]) : 0;
        const end = range[2] ? Number(range[2]) : size - 1;
        res.statusCode = 206;
        res.setHeader('Content-Range', `bytes ${start}-${end}/${size}`);
        res.setHeader('Content-Length', end - start + 1);
        const part = fs.createReadStream(file, { start, end });
        req.on('close', () => part.destroy());
        part.pipe(res);
      });
    },
  };
}

export default defineConfig({
  plugins: [react(), localMedia()],
  server: { port: 5180 },
});
