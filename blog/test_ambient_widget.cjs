const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { test } = require('node:test');
const { runInNewContext } = require('node:vm');

const template = readFileSync(join(__dirname, 'templates/blog/base.html'), 'utf8');
const script = template.split('<script>').find(s => s.includes("getElementById('ambientMusicWidget')")).split('</script>')[0];

function setup({ volume = '0', restore = false, denied = false, ready = true, track = 'test' } = {}) {
    const player = new EventTarget();
    const toggle = new EventTarget();
    const panel = new EventTarget();
    const widget = new EventTarget();
    const classes = new Set();
    widget.dataset = { volume, trackId: 'test' };
    widget.classList = {
        add: name => classes.add(name), remove: name => classes.delete(name),
        contains: name => classes.has(name),
    };
    widget.querySelector = () => panel;
    const elements = {
        ambientMusicPlayer: player, ambientMusicWidget: widget, ambientMusicToggle: toggle,
        ambientMusicToggleIcon: {}, ambientMusicStatus: {},
    };
    const document = { getElementById: id => elements[id] };
    toggle.setAttribute = (key, value) => { toggle[key] = value; };
    toggle.focus = () => { document.activeElement = toggle; };
    panel.contains = el => el === panel;
    const window = new EventTarget();
    const timers = new Set();
    window.setTimeout = fn => { timers.add(fn); return fn; };
    window.clearTimeout = fn => timers.delete(fn);
    window.setInterval = () => {};
    const saved = new Map([
        ['blogAmbientMusic:playing', restore ? '1' : '0'],
        ['blogAmbientMusic:time', '24'],
        ['blogAmbientMusic:track', track],
    ]);
    const sessionStorage = { getItem: key => saved.get(key), setItem: (key, val) => saved.set(key, val) };
    const localStorage = { getItem: () => '0.83', setItem() {} };
    Object.assign(player, {
        currentTime: 0, duration: 120, readyState: ready ? 4 : 0, paused: true, calls: 0,
        play() {
            this.calls++;
            if (denied) return Promise.reject(new Error('Autoplay denied'));
            this.paused = false;
            this.dispatchEvent(new Event('play'));
            return Promise.resolve();
        },
        pause() {
            this.paused = true;
            this.dispatchEvent(new Event('pause'));
        },
    });
    runInNewContext(script, { document, window, sessionStorage, localStorage });
    return { player, toggle, panel, widget, document, saved, classes, timers,
        status: elements.ambientMusicStatus, click: () => toggle.dispatchEvent(new Event('click')) };
}

test('the configured volume including zero supersedes a stale browser value', () => {
    assert.equal(setup().player.volume, 0);
    assert.equal(setup({ volume: '35' }).player.volume, 0.35);
});

test('blocked restore clears the resume flag and keeps Play available', async () => {
    const c = setup({ restore: true, denied: true });
    await new Promise(resolve => setImmediate(resolve));
    assert.equal(c.player.calls, 1);
    assert.equal(c.toggle['aria-pressed'], 'false');
    assert.equal(c.saved.get('blogAmbientMusic:playing'), '0');
    assert.equal(c.status.textContent, 'Klikni za reprodukciju');
});

test('resume only restores time and playback for the same track', () => {
    const changed = setup({ restore: true, track: 'old' });
    assert.equal(changed.player.calls, 0);
    assert.equal(changed.player.currentTime, 0);
    const same = setup({ restore: true });
    assert.equal(same.player.calls, 1);
    assert.equal(same.player.currentTime, 24);
});

test('manual pause wins over delayed readiness and a pending play callback', async () => {
    const c = setup({ restore: true, ready: false });
    c.click();
    c.click();
    c.player.dispatchEvent(new Event('canplay'));
    await new Promise(resolve => setImmediate(resolve));
    assert.equal(c.player.calls, 1);
    assert.equal(c.toggle['aria-pressed'], 'false');
    assert.equal(c.saved.get('blogAmbientMusic:playing'), '0');
});

test('the credits stay visible while focused and Escape returns to the toggle', () => {
    const c = setup();
    c.click();
    c.document.activeElement = c.panel;
    c.timers.forEach(fn => fn());
    assert.ok(c.classes.has('is-open'));
    c.widget.dispatchEvent(Object.assign(new Event('keydown'), { key: 'Escape' }));
    assert.equal(c.document.activeElement, c.toggle);
    assert.ok(!c.classes.has('is-open'));
    assert.equal(c.player.paused, false);
});
