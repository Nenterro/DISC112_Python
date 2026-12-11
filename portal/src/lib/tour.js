// The site tour: a short walk through the real pages, before the first video.
// Each step names the page it shows (route) and the part of the page it points at
// (target, a CSS selector). If that part isn't on screen (a phone, or the sidebar
// hidden), the step is shown in the middle of the page with its `hidden` text.
// Whether the tour was finished or skipped is kept with the onboarding state
// (lib/progress.js), so Home and video 1.1 stop offering it.
import { useSyncExternalStore } from 'react';
import { markOnboarding } from './progress';
import { allVideos } from './course';

const firstVideo = () => allVideos.find((v) => v.available);
const LAB = 'lab8'; // the lab page the tour shows: Unit 1's first lab

export const TOUR_STEPS = [
  {
    route: '/',
    title: 'Welcome to the course site',
    body: 'This tour shows where everything is and what it does. It takes about two minutes. Leave it any time with Skip or the Esc key, and take it again from "Site tour" in the menu.',
  },
  {
    route: '/', target: '.sidebar .sb-scroll',
    title: 'The course menu',
    body: 'Every unit is listed here. Open a unit to see its videos in watch order. A tick means you watched it; a small bar means you started it.',
    hidden: 'The course menu opens with the ☰ button at the top left. It lists every unit and its videos in watch order.',
  },
  {
    route: '/', target: '.sidebar .sb-search',
    title: 'Jump to a video',
    body: 'Type part of a video\'s title or its number, like 1.6, and press Enter. Pressing / anywhere on the site brings you here.',
    hidden: 'In the menu (☰, top left) there is a search box: type part of a video\'s title or its number, like 1.6.',
  },
  {
    route: '/', target: '.sidebar a[href="/start"]',
    title: 'Start here',
    body: 'Sets up your computer for the labs: install Python, open IDLE, make your lab folder and connect it. The number shows how many of the five steps are done.',
    hidden: '"Start here" in the menu sets up your computer for the labs: install Python, open IDLE, make your lab folder and connect it.',
  },
  {
    route: '/', target: '.sidebar a[href="/folder"]',
    title: 'My lab folder',
    body: 'Connect the folder where you save your labs. You see your files here, and the site can create a lab file for you with the header and task headings ready. Once connected, the tutor can read those files when you ask it about your code.',
    hidden: '"My lab folder" in the menu connects the folder where you save your labs, so you can see your files and create lab files from the site.',
  },
  {
    route: '/', target: '.sidebar a[href="/device"]',
    title: 'This device',
    body: 'There are no accounts: your progress is saved in this browser. On a different computer or browser you start fresh. This page lets you download a backup of your progress and restore it somewhere else.',
    hidden: 'There are no accounts: your progress is saved in this browser. "This device" in the menu lets you back it up and restore it on another computer.',
  },
  {
    route: '/', target: '.hero .continue',
    title: 'Your next step',
    body: 'Home always shows the one thing to do next: the next video, in order. When you finish a unit\'s concept videos, it offers you a choice: practice, or the lab.',
  },
  {
    route: '/', target: '.unit-grid',
    title: 'Units',
    body: 'Each unit gets you ready for one or more labs. The coloured chips count its three parts: Concepts, Practice and Labs.',
  },
  {
    route: '/unit/1', target: '.tabs',
    title: 'Inside a unit: three parts',
    body: 'Concepts are the videos you need: watch them in order, because each one only uses ideas from the ones before it. Practice is extra problems you write and check right on the page (optional). Labs are the lab sheets, with the guide video\'s sections under each task.',
  },
  {
    route: () => `/watch/${firstVideo()?.slug}`, target: '.vp',
    title: 'The video player',
    body: 'Space plays and pauses. The arrow keys go back or forward 5 seconds. CC turns captions on or off, and you can change the speed. Your place is saved, so you can leave and carry on later.',
  },
  {
    route: () => `/watch/${firstVideo()?.slug}`, target: '.watch-actions',
    title: 'Watched, and what\'s next',
    body: 'A video counts as watched once you reach the last part of it, or mark it yourself here. Next takes you to the next video in the unit.',
  },
  {
    route: () => `/watch/${firstVideo()?.slug}`, target: '.ci-list',
    title: 'Check-in questions',
    body: 'Some videos pause for a short question about what you just saw. Some ask you to pick an answer, others to write a line or two of code and run it right in the question. You can answer, skip, try again later from this list, or switch the pauses off.',
  },
  {
    route: () => `/watch/${firstVideo()?.slug}`, target: '.watch-side .chapters',
    title: 'Chapters',
    body: 'Each video is split into chapters. Click one to jump straight to it; the one playing is highlighted.',
    hidden: 'Below the video is a list of chapters. Click one to jump straight to it.',
  },
  {
    route: () => `/watch/${firstVideo()?.slug}`, target: '.dock--open, .dock-fab',
    title: 'The tutor',
    body: 'Ask about Python, the video you\'re watching, a question that\'s open, or a lab task. It knows which page you\'re on and where you are in the video. It gives hints first, and shows code only if you ask after you\'ve tried. Close it with ×, and bring it back with "Ask the tutor".',
    hidden: 'The tutor answers questions about Python, the videos and the labs, on every page. It gives hints first, and shows code only if you ask after you\'ve tried.',
  },
  {
    route: `/lab/${LAB}`, target: '.sheet',
    title: 'A lab page',
    body: 'The lab sheet, as it\'s handed out, split into its tasks. Read a task and try it yourself first.',
  },
  {
    route: `/lab/${LAB}`, target: '.sheet-gap:not([data-part="intro"])',
    title: 'Guide sections under each task',
    body: 'Under each task are the guide video\'s sections for that task. Stuck, or want to check your work? Click a section to watch just that part. Guide videos open only from here.',
  },
  {
    route: `/lab/${LAB}`, target: '.unit-head .btn--primary',
    title: 'Create your lab file',
    body: 'Makes the .py file for this lab, with the right name and the header and task headings ready. It saves it in your lab folder if you connected one, or downloads it if not.',
  },
  {
    route: () => `/watch/${firstVideo()?.slug}`,
    title: 'That\'s the site',
    body: 'You can take this tour again any time from "Site tour" in the menu. Ready? Start with the first video.',
    finish: true,
  },
];

export const routeOf = (step) => (typeof step.route === 'function' ? step.route() : step.route);
export const firstVideoOf = firstVideo;

// ---- which step is showing (null when the tour is off) ---------------------------
let current = null;
const listeners = new Set();
const set = (v) => { current = v; listeners.forEach((l) => l()); };
const subscribe = (l) => { listeners.add(l); return () => listeners.delete(l); };
export const useTourStep = () => useSyncExternalStore(subscribe, () => current);

export const startTour = () => set(0);
export const goToStep = (i) => set(Math.max(0, Math.min(TOUR_STEPS.length - 1, i)));
export function endTour(how) { // how: 'done' | 'skipped'
  markOnboarding({ tour: how, tourAt: Date.now() });
  set(null);
}
