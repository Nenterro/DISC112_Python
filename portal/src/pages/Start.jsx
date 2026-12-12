import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import Icon from '../components/Icon';
import CreateFile from '../components/CreateFile';
import { allVideos, units } from '../lib/course';
import { markOnboarding, setStepDone, useOnboarding } from '../lib/progress';
import { useFolderMode, useLiveFolder, useSnapshotFolder } from '../lib/useFolder';
import { START_STEPS } from '../lib/onboarding';
import { startTour } from '../lib/tour';
import './Start.css';

const DOWNLOADS = 'https://www.python.org/downloads/';
const guessOs = () => (/Mac|iPhone|iPad/.test(navigator.userAgentData?.platform || navigator.platform || navigator.userAgent) ? 'mac' : 'windows');

export default function Start() {
  const onboarding = useOnboarding();
  const done = onboarding.steps || {};
  const [step, setStep] = useState(() => Math.max(0, START_STEPS.findIndex((s) => !done[s.key])));
  const [os, setOs] = useState(guessOs);
  const count = START_STEPS.filter((s) => done[s.key]).length;
  const current = START_STEPS[step];
  const first = allVideos.find((v) => v.available);

  useEffect(() => { if (!onboarding.seen) markOnboarding({ seen: Date.now() }); }, [onboarding.seen]);
  useEffect(() => { window.scrollTo(0, 0); }, [step]);

  const toggle = () => setStepDone(current.key, !done[current.key]);
  const next = () => {
    if (!done[current.key]) setStepDone(current.key, true);
    if (step < START_STEPS.length - 1) setStep(step + 1);
  };

  return (
    <div className="page start">
      <header className="unit-head">
        <p className="eyebrow"><Icon name="flag" size={14} /> Start here</p>
        <h1>Set up your computer for the course</h1>
        <p className="lede">Five short steps. You need them before the first lab, and they take about 15 minutes. Each step has a Done button so you can see what's left, and you can come back here any time from the menu.</p>
      </header>

      <ol className="stepper" aria-label="Set-up steps">
        {START_STEPS.map((s, i) => (
          <li key={s.key}>
            <button className={`stepper-step ${i === step ? 'on' : ''} ${done[s.key] ? 'stepper-step--done' : ''}`} onClick={() => setStep(i)} aria-current={i === step ? 'step' : undefined}>
              <span className="stepper-dot">{done[s.key] ? <Icon name="check" size={14} /> : i + 1}</span>
              <span className="stepper-title">{s.title}</span>
            </button>
          </li>
        ))}
      </ol>
      <p className="stepper-count">{count === START_STEPS.length ? 'All five steps are done.' : `${count} of ${START_STEPS.length} done`}</p>

      <section className="card start-step">
        <h2 className="start-title"><span>Step {step + 1}</span> {current.title}</h2>
        {current.key === 'about' && <About />}
        {current.key === 'install' && <Install os={os} setOs={setOs} onSkip={next} />}
        {current.key === 'idle' && <OpenIdle os={os} setOs={setOs} />}
        {current.key === 'folder' && <MakeFolder os={os} setOs={setOs} />}
        {current.key === 'connect' && <Connect onConnected={() => !done.connect && setStepDone('connect', true)} />}

        <div className="start-actions">
          <button className={`btn ${done[current.key] ? 'btn--done' : ''}`} onClick={toggle} aria-pressed={!!done[current.key]}>
            <Icon name="check" size={16} /> {done[current.key] ? 'Done' : 'Mark as done'}
          </button>
          {step > 0 && <button className="btn" onClick={() => setStep(step - 1)}><Icon name="back" size={16} /> Back</button>}
          {step < START_STEPS.length - 1 ? (
            <button className="btn btn--primary" onClick={next}>Done, next step <Icon name="chevron" size={16} /></button>
          ) : first && (<>
            {!onboarding.tour && <button className="btn btn--primary" onClick={() => { if (!done[current.key]) setStepDone(current.key, true); startTour(); }}>Take the site tour <Icon name="chevron" size={16} /></button>}
            <Link className={`btn ${onboarding.tour ? 'btn--primary' : ''}`} to={`/watch/${first.slug}`} onClick={() => !done[current.key] && setStepDone(current.key, true)}>
              Start video {first.id}: {first.title} <Icon name="chevron" size={16} />
            </Link>
          </>)}
        </div>
      </section>

      {count < START_STEPS.length && (
        <p className="start-skip">
          Already set up, or want to watch first?{' '}
          <Link to="/" className="text-link" onClick={() => markOnboarding({ skipped: true })}>Skip for now</Link>. Video 1.1 needs nothing installed to watch.
        </p>
      )}
    </div>
  );
}

// The steps for the student's system first (guessed from the browser), with a
// link to the other system's steps.
function OsSwitch({ os, setOs }) {
  const other = os === 'mac' ? 'windows' : 'mac';
  const label = { windows: 'Windows', mac: 'a Mac' };
  return (
    <p className="os-switch">
      <Icon name="device" size={15} /> Showing the steps for <strong>{label[os]}</strong>.{' '}
      <button className="text-link" onClick={() => setOs(other)}>Using {label[other]}? Show those steps instead.</button>
    </p>
  );
}

// A screenshot of the step (public/start/). Red outlines mark what to click; other
// people's file names in them are blurred.
function Shot2({ src, alt, caption }) {
  return (
    <figure className="start-shot">
      <img src={`/start/${src}`} alt={alt} loading="lazy" />
      {caption && <figcaption>{caption}</figcaption>}
    </figure>
  );
}

// A clearly marked gap for a screenshot the instructor will add later.
function Shot({ children }) {
  return <div className="shot" role="img" aria-label={`Screenshot to come: ${children}`}><Icon name="device" size={18} /> <span><strong>Screenshot to come:</strong> {children}</span></div>;
}

function About() {
  const unitCount = units.length;
  return (
    <div className="start-body">
      <p>This is a free video course for <strong>DISC 112</strong>. It teaches Python from the very beginning. You don't need to have written any code before.</p>
      <h3>How it works</h3>
      <ul>
        <li>The course has {unitCount} units. Each unit prepares you for one or more of your labs.</li>
        <li>Each unit has three parts:
          <ul>
            <li><strong className="c-concepts">Concepts</strong>: the videos you need. Watch them in order, because each one only uses ideas from the videos before it.</li>
            <li><strong className="c-practice">Practice</strong>: extra problems if you want more practice, which you can write and check right on the page. They're optional.</li>
            <li><strong className="c-labs">Labs</strong>: each lab sheet, exactly as it is handed out, with the guide video's sections underneath. Try the lab yourself first, then use the guide if you get stuck or want to check your work.</li>
          </ul>
        </li>
        <li>Some videos stop now and then for a short question about what you've seen. You can answer it, skip it, or turn the questions off.</li>
        <li>The tutor on the right of every page answers questions about Python, the videos, the labs and your own code. It gives hints first.</li>
      </ul>
      <h3>What you need</h3>
      <ul>
        <li>A Windows or Mac computer. A phone or tablet can play the videos, but you need a computer to write and run programs.</li>
        <li>Chrome or Edge works best for this site: it can show your lab files as you save them, and create lab files for you. Safari and Firefox work too, with a few extra clicks.</li>
      </ul>
      <h3>Your progress</h3>
      <p>The site remembers which videos you've watched, but only in this browser on this computer. There's no account. To move your progress to another computer, use <Link to="/device" className="text-link">This device</Link> to download a backup and restore it there.</p>
    </div>
  );
}

function Install({ os, setOs, onSkip }) {
  return (
    <div className="start-body">
      <p>Python is the language you'll write in. Installing it also installs <strong>IDLE</strong>, the program you write and run your code in, in every video and every lab. The videos were made with <strong>Python 3.12</strong>. Any newer version (3.13, 3.14 and so on) works for this course too; a few error messages may be worded a little differently from the videos.</p>

      <h3>First: do you already have Python?</h3>
      <OsSwitch os={os} setOs={setOs} />
      {os === 'windows' ? (
        <ol className="start-steps">
          <li>Click the <strong>Start</strong> button (the Windows logo) and type <strong>IDLE</strong>.</li>
          <li>If you see something like <strong>IDLE (Python 3.12 64-bit)</strong>, click it. If nothing called IDLE appears, you don't have Python yet: go to <a href="#install" className="text-link">Install it</a> below.</li>
        </ol>
      ) : (
        <ol className="start-steps">
          <li>Open <strong>Finder</strong> and click <strong>Applications</strong> in the list on the left.</li>
          <li>Look for a folder called <strong>Python 3.</strong> followed by a number, for example <strong>Python 3.12</strong>. If it's there, open it and double-click <strong>IDLE</strong>. If there's no such folder, you don't have Python yet: go to <a href="#install" className="text-link">Install it</a> below.</li>
        </ol>
      )}
      <p>When IDLE opens, read the first line of its window. It starts with <strong>Python</strong> and a version number, for example <code>Python 3.12.10</code>. The number after <code>3.</code> must be <strong>12 or more</strong>: 3.12, 3.13, 3.14 and anything higher are all fine; 3.11 or lower is too old.</p>
      {os === 'windows'
        ? <Shot2 src="win-idle-version.png" alt="The IDLE shell. Its first line starts with Python 3.15.3; the version number is circled." caption="The version is the number right after Python on the first line (here 3.15.3)." />
        : <Shot>the first line of the IDLE shell, with the version number circled</Shot>}
      <div className="start-inline">
        <button className="btn" onClick={onSkip}><Icon name="check" size={16} /> I have Python 3.12 or newer: skip to the next step</button>
      </div>
      <p className="start-note">If the version is lower than 3.12, install a new one as below. The new version is added alongside the old one; when you open IDLE, choose the one with the higher number.</p>

      <h3 id="install">Install it</h3>
      {os === 'windows' ? (
        <ol className="start-steps">
          <li>Open the official download page: <a href={DOWNLOADS} target="_blank" rel="noreferrer" className="text-link">python.org/downloads</a></li>
          <li>Find the part of the page for <strong>Windows</strong>. python.org offers two ways to install. For this course, use the <strong>standalone installer</strong>: click the link to it (the file it downloads ends in <code>.exe</code>, for example <code>python-3.15.3-amd64.exe</code>, though the numbers change with each new version). The other option, the "install manager", is aimed at people who use the command line.
            <Shot2 src="pyorg-windows.png" alt="python.org/downloads on Windows: a yellow Download Python install manager button, and under it the line Or get the standalone installer for Python 3.15.3, with that link outlined." caption="Click the link after “Or get the standalone installer for”, not the yellow button." />
          </li>
          <li>Open the file you downloaded. It's in your <strong>Downloads</strong> folder, and most browsers also show it in a list at the top or bottom of the window.</li>
          <li>On the installer's first screen, tick the box <strong>Add python.exe to PATH</strong> at the bottom. Then click <strong>Install Now</strong>. Install Now includes IDLE.
            <Shot2 src="win-installer.png" alt="The installer's first screen, Install Python 3.15.3 (64-bit), with Add python.exe to PATH ticked at the bottom and Install Now outlined." caption="Tick “Add python.exe to PATH” first, then click Install Now." />
          </li>
          <li>If Windows asks <em>"Do you want to allow this app to make changes to your device?"</em>, click <strong>Yes</strong>.</li>
          <li>Wait for the bar to fill. When it says <strong>Setup was successful</strong>, click <strong>Close</strong>.
            <Shot2 src="win-success.png" alt="The installer showing Setup was successful, with the Close button outlined." />
          </li>
          <li>Now find IDLE: click <strong>Start</strong>, type <strong>IDLE</strong>, and click the result that says IDLE and Python with your new version number.</li>
        </ol>
      ) : (
        <ol className="start-steps">
          <li>Open the official download page: <a href={DOWNLOADS} target="_blank" rel="noreferrer" className="text-link">python.org/downloads</a></li>
          <li>Find the part of the page for <strong>macOS</strong> and click its download link. A file ending in <code>.pkg</code> downloads. It works on Macs with an Intel chip and with an Apple chip.
            <Shot2 src="pyorg-macos.png" alt="python.org/downloads on a Mac: a yellow Download Python 3.15.3 button, outlined." />
          </li>
          <li>Open your <strong>Downloads</strong> folder and double-click that file.</li>
          <li>Click <strong>Continue</strong> on each screen. When the licence appears, click <strong>Continue</strong> and then <strong>Agree</strong>. Then click <strong>Install</strong>.
            <Shot>the installer with the Install button</Shot>
          </li>
          <li>Your Mac asks for the password you use to log in to it. Type it and confirm.</li>
          <li>When it says the installation was successful, click <strong>Close</strong>. A Finder window with a <strong>Python 3.</strong>… folder may open: that's where IDLE is. If you're asked whether to keep the installer, you can move it to the Bin.
            <Shot>the Python folder in Applications, with IDLE</Shot>
          </li>
          <li>From now on IDLE is in <strong>Applications</strong>, in the <strong>Python 3.</strong>… folder.</li>
        </ol>
      )}

      <h3>Chromebook, tablet, or a computer where you can't install programs?</h3>
      <p>This course needs a Windows or Mac computer where you're allowed to install programs, because every lab is written and run in IDLE. A Chromebook, an iPad, or a computer that blocks installing (for example a library or office computer) won't work for the labs. Ask your TA what to use: for example a lab computer on campus.</p>

      <h3>If something goes wrong</h3>
      <details className="start-trouble">
        <summary>I installed Python, but I can't find IDLE</summary>
        {os === 'windows' ? (
          <p>Click <strong>Start</strong> and type <strong>IDLE</strong> (not "Python"). It's also in the Start menu's list of all apps, inside a folder named after your Python version. If it isn't anywhere, the install may not have finished: open the installer file from Downloads again. If it offers to repair the installation, choose that; otherwise install again with <strong>Install Now</strong>.</p>
        ) : (
          <p>Open <strong>Finder</strong>, then <strong>Applications</strong>, then the <strong>Python 3.</strong>… folder: IDLE is inside. If there's no Python folder in Applications, the install didn't finish: double-click the <code>.pkg</code> file in Downloads again.</p>
        )}
      </details>
      <details className="start-trouble">
        <summary>I typed "python" and the Microsoft Store opened</summary>
        <p>Windows has built-in shortcuts called python that open the Microsoft Store page for Python. This course doesn't need you to type python anywhere: open <strong>IDLE</strong> from the Start menu instead, and close the Store. You don't need the Store version.</p>
        <p>If the Store keeps opening in a place where you do want to type python later, open Windows <strong>Settings</strong>, search for <strong>app execution aliases</strong>, and turn off the entries for python.</p>
      </details>
      <details className="start-trouble">
        <summary>IDLE says a version lower than 3.12</summary>
        <p>You have an older Python as well. Install a new one as above, then open the IDLE that shows the newer number (on Windows the Start menu shows the version next to each IDLE; on a Mac each version has its own folder in Applications).</p>
      </details>
    </div>
  );
}

function OpenIdle({ os, setOs }) {
  return (
    <div className="start-body">
      <p>IDLE is where you write and run your Python programs. Video 1.1 shows it in detail; here you only check that it opens.</p>
      <OsSwitch os={os} setOs={setOs} />
      {os === 'windows' ? (
        <ol className="start-steps">
          <li>Click the <strong>Start</strong> button (the Windows logo) and type <strong>IDLE</strong>.</li>
          <li>Click the result that says <strong>IDLE</strong> and your Python version, for example <strong>IDLE (Python 3.12 64-bit)</strong>.
            <Shot2 src="win-start-idle.png" alt="The Start menu after typing IDLE: the best match is IDLE, an App, outlined." caption="Your version number may be different; any 3.12 or higher is fine." />
          </li>
          <li>Tip: while IDLE is open, right-click its icon on the taskbar and choose <strong>Pin to taskbar</strong>. Next time you can open it with one click.</li>
        </ol>
      ) : (
        <ol className="start-steps">
          <li>Open <strong>Finder</strong>, click <strong>Applications</strong> in the list on the left, and open the <strong>Python 3.</strong>… folder (for example Python 3.12).</li>
          <li>Double-click <strong>IDLE</strong>. (Another way: press Command and Space together, type <strong>IDLE</strong>, and press Return.)
            <Shot>the Python folder in Applications, with IDLE</Shot>
          </li>
          <li>Tip: while IDLE is open, right-click (or Control-click) its icon in the Dock, choose <strong>Options</strong>, then <strong>Keep in Dock</strong>.</li>
        </ol>
      )}
      <h3>Check that it works</h3>
      <ol className="start-steps">
        <li>The window that opens is called the <strong>shell</strong>. Its first line starts with <strong>Python</strong> and the version: it should be 3.12 or higher. If it's lower, see Step 2.</li>
        <li>Click after the <code>&gt;&gt;&gt;</code> at the bottom, type <code>print('Hello')</code> and press Enter.</li>
        <li>The word <strong>Hello</strong> appears on the next line, in blue. That's your first Python instruction. Video 1.1 explains what each part of it means.
          {os === 'windows'
            ? <Shot2 src="win-idle-hello.png" alt="The IDLE shell: after the >>> prompt, print('Hello') was typed, and the next line shows Hello in blue." />
            : <Shot>the IDLE shell after print('Hello')</Shot>}
        </li>
      </ol>
    </div>
  );
}

function MakeFolder({ os, setOs }) {
  return (
    <div className="start-body">
      <p>Your lab sheets ask you to keep your work in a folder called <strong>DISC112 Labs</strong>, inside your <strong>Documents</strong> folder. Make it once now and save every lab file in it.</p>
      <OsSwitch os={os} setOs={setOs} />
      {os === 'windows' ? (
        <ol className="start-steps">
          <li>Open <strong>File Explorer</strong>: click the yellow folder icon on the taskbar, or press the Windows key and E together.</li>
          <li>Click <strong>Documents</strong> in the list on the left.</li>
          <li>Right-click an empty part of the window, then choose <strong>New</strong>, then <strong>Folder</strong>.</li>
          <li>Type <strong>DISC112 Labs</strong> as the name and press Enter.
            <Shot2 src="win-documents.png" alt="File Explorer in Documents, with the new DISC112 Labs folder outlined among the other folders." caption="Other folder names are blurred: yours will be different." />
          </li>
        </ol>
      ) : (
        <ol className="start-steps">
          <li>Open <strong>Finder</strong> (the blue and white face in the Dock).</li>
          <li>Click <strong>Documents</strong> in the list on the left. (If it isn't there: in the menu bar at the top of the screen, click <strong>Go</strong>, then <strong>Documents</strong>.)</li>
          <li>In the menu bar, click <strong>File</strong>, then <strong>New Folder</strong>.</li>
          <li>Type <strong>DISC112 Labs</strong> as the name and press Return.
            <Shot>Documents with the new DISC112 Labs folder</Shot>
          </li>
        </ol>
      )}
      <h3>Saving a file from IDLE into it</h3>
      <p>In IDLE's editor, click <strong>File</strong>, then <strong>Save</strong>. In the window that opens, go to <strong>Documents</strong>, open <strong>DISC112 Labs</strong>, type the file name your lab sheet asks for, and click <strong>Save</strong>. Video 1.1 shows this step by step.</p>
      {os === 'windows' && <p className="start-note">On some computers Documents is inside <strong>OneDrive</strong>. That's fine: use that Documents folder.</p>}
    </div>
  );
}

function Connect({ onConnected }) {
  const mode = useFolderMode();
  const live = useLiveFolder({ enabled: mode === 'live' });
  const snapshot = useSnapshotFolder({ enabled: mode === 'snapshot' });
  const [creating, setCreating] = useState(false);
  const connected = mode === 'live' ? live.granted : !!snapshot.snap;

  // Connecting the folder here counts as doing the step (once, when it happens).
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { if (connected) onConnected(); }, [connected]);

  if (mode === 'snapshot') {
    return (
      <div className="start-body">
        <input {...snapshot.inputProps} />
        <p>This browser (Safari or Firefox) can't stay connected to a folder. You can still choose your folder to see a copy of your files on this site, and press <strong>Refresh</strong> after you save in IDLE. When the site makes a lab file for you, it downloads it, and you move it into DISC112 Labs.</p>
        <p className="start-note">For the full features (files that update by themselves, and lab files saved straight into your folder), open this site in Chrome or Edge.</p>
        <ol className="start-steps">
          <li>Click <strong>Choose folder</strong> below.</li>
          <li>Open <strong>Documents</strong>, click <strong>DISC112 Labs</strong> once, and click <strong>Upload</strong> (or <strong>Select</strong>). Your browser calls this an upload, but nothing leaves your computer.</li>
        </ol>
        <div className="start-connect">
          {snapshot.snap ? <span className="start-ok"><Icon name="check" size={16} /> Showing a copy of <strong>{snapshot.snap.name}</strong></span> : null}
          <button className="btn btn--primary" onClick={snapshot.choose} disabled={snapshot.busy}><Icon name="folder" size={16} /> {snapshot.snap ? 'Choose again' : 'Choose folder'}</button>
          {snapshot.snap && <Link to="/folder" className="btn">Open My lab folder</Link>}
        </div>
      </div>
    );
  }

  return (
    <div className="start-body">
      <p>Connecting the folder lets this site show your lab files beside each lab task, update them every time you save in IDLE, and create a new lab file for you with the header already in it. Your files stay on your computer: nothing is uploaded.</p>
      <ol className="start-steps">
        <li>Click <strong>Choose folder</strong> below.</li>
        <li>In the window that opens, go to <strong>Documents</strong>, click <strong>DISC112 Labs</strong> once, and click <strong>Select Folder</strong>.
          <Shot2 src="win-picker.png" alt="Chrome's window Select where this site can save changes, open at Documents, with DISC112 Labs selected and the Select Folder button outlined." caption="Chrome on Windows. Other folder names are blurred." />
        </li>
        <li>Your browser asks <strong>Allow this site to edit files?</strong> Click <strong>Allow</strong>. This lets the site see your lab files and save a new one when you ask it to. It only ever saves a file when you click a Create button.
          <Shot2 src="win-allow.png" alt="Chrome asking Allow this site to edit files? python.huzaifa.page will be able to edit files in DISC112 Labs, with the Allow button outlined." />
        </li>
        <li>On a later visit the browser may ask once more. One click on <strong>Allow access</strong> is enough.</li>
      </ol>
      <div className="start-connect">
        {live.folders === null ? null : connected ? (
          <>
            <span className="start-ok"><Icon name="check" size={16} /> Connected to <strong>{live.active.name}</strong></span>
            <button className="btn" onClick={() => setCreating(true)}><Icon name="file" size={16} /> Try it: create a practice file</button>
            <Link to="/folder" className="btn">Open My lab folder</Link>
          </>
        ) : live.active ? (
          <button className="btn btn--primary" onClick={() => live.reconnect(live.active)}><Icon name="lock" size={16} /> Allow access to {live.active.name}</button>
        ) : (
          <button className="btn btn--primary" onClick={live.connect}><Icon name="folder" size={16} /> Choose folder</button>
        )}
      </div>
      {creating && <CreateFile folder={live.active} onClose={() => setCreating(false)} onCreated={() => live.rescan()} />}
    </div>
  );
}
