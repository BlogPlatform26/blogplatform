const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');
const { test } = require('node:test');

const source = readFileSync(join(__dirname, 'templates/blog/components/calendar_return_focus.html'), 'utf8')
    .match(/<script>([\s\S]*?)<\/script>/)[1];

function calendar() {
    const events = {};
    const frames = [];
    const location = { href: 'https://example.test/blog/test/?month=12' };
    const history = {
        state: { unrelated: 5 },
        replaceState(state) { this.state = state; },
    };
    const document = { body: {}, querySelectorAll: () => [day] };
    const day = {
        href: 'https://example.test/post/42/',
        addEventListener(name, callback) { events[name] = callback; },
        getClientRects: () => [{}],
        focus() { document.activeElement = day; },
        scrollIntoView() { day.scrolled = true; },
    };
    const window = { addEventListener(name, callback) { events[name] = callback; } };
    const navigation = { type: 'back_forward' };
    runInNewContext(source, {
        Object, document, window, location, history,
        requestAnimationFrame: callback => frames.push(callback),
        performance: { getEntriesByType: () => [navigation] },
    });
    day.focus();
    return { day, document, history, location, navigation, frames,
        activate: (options = {}) => events.click({ detail: 0, ...options }),
        show: (persisted = false) => events.pageshow({ persisted }),
    };
}

test('return restores focus synchronously once and preserves unrelated history state', () => {
    const c = calendar();
    c.activate();
    c.document.activeElement = c.document.body;
    c.show();
    assert.equal(c.document.activeElement, c.day);
    assert.equal(c.history.state.unrelated, 5);
    assert.equal(c.history.state.blogCalendarReturn, undefined);
    c.frames.shift()();
    assert.ok(c.day.scrolled);
    c.document.activeElement = c.document.body;
    c.show();
    assert.equal(c.document.activeElement, c.document.body);
});

test('cached return respects a fast Tab before scroll restoration', () => {
    const c = calendar();
    c.activate();
    c.navigation.type = 'navigate';
    c.document.activeElement = c.document.body;
    c.show(true);
    assert.equal(c.document.activeElement, c.day);
    assert.ok(c.day.scrolled);
    c.day.scrolled = false;
    c.document.activeElement = {};
    c.frames.shift()();
    assert.ok(!c.day.scrolled);
});

test('reload, stale links, hidden dates and existing focus are left alone', () => {
    for (const change of [
        c => { c.navigation.type = 'reload'; },
        c => { c.day.href += 'new/'; },
        c => { c.location.href += '&year=2025'; },
        c => { c.day.getClientRects = () => []; },
        c => { c.document.activeElement = {}; },
    ]) {
        const c = calendar();
        c.activate();
        c.document.activeElement = c.document.body;
        change(c);
        const initial = c.document.activeElement;
        c.show();
        assert.equal(c.document.activeElement, initial);
        assert.equal(c.history.state.blogCalendarReturn, undefined);
    }
});

test('pointer, modified, cancelled and new-tab clicks do not set a return target', () => {
    const c = calendar();
    for (const options of [{ detail: 1 }, { ctrlKey: true }, { metaKey: true },
        { altKey: true }, { shiftKey: true }, { defaultPrevented: true }]) {
        c.activate(options);
        assert.equal(c.history.state.blogCalendarReturn, undefined);
    }
    c.day.target = '_blank';
    c.activate();
    assert.equal(c.history.state.blogCalendarReturn, undefined);
});

test('unavailable history writes and non-object state do not break activation', () => {
    const c = calendar();
    c.history.state = 'foreign';
    c.activate();
    assert.equal(c.history.state, 'foreign');
    c.history.state = null;
    c.history.replaceState = () => { throw Error('unavailable'); };
    assert.doesNotThrow(() => c.activate());
});

test('Special calendar focus has room for fractional scrolling without moving other calendars', () => {
    const script = readFileSync(join(__dirname, 'templates/blog/base.html'), 'utf8')
        .match(/document\.querySelectorAll\("\.calendar-scroll-region"\)\.forEach[\s\S]*?\n    \}\);/)[0];
    const region = {
        clientWidth: 244, scrollWidth: 314, clientLeft: 0, scrollLeft: 70,
        getBoundingClientRect: () => ({ left: 0 }),
        addEventListener(name, callback) { this[name] = callback; },
    };
    runInNewContext(script, { document: { querySelectorAll: () => [region] } });
    function focus(left, special) {
        const day = {
            hasAttribute: name => special && name === 'data-calendar-day',
            getBoundingClientRect: () => ({ left, right: left + 44 }),
        };
        region.focusin({ target: { closest: () => day } });
    }
    focus(-25, true);
    assert.equal(region.scrollLeft, 44);
    focus(225, true);
    assert.equal(region.scrollLeft, 70);
    focus(-25, false);
    assert.equal(region.scrollLeft, 45);
    focus(45, true);
    assert.equal(region.scrollLeft, 45);
});
