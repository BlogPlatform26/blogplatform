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
        closest: () => null,
        getClientRects: () => [{}],
        focus() { document.activeElement = day; },
        scrollIntoView() { day.scrolled = true; },
    };
    const window = { innerHeight: 900, addEventListener(name, callback) { events[name] = callback; } };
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

function scrolledCalendar() {
    const c = calendar();
    const region = {
        scrollWidth: 344, clientWidth: 240, clientLeft: 0, scrollLeft: 104,
        getBoundingClientRect() { return { left: 30, right: 30 + this.clientWidth }; },
    };
    c.day.closest = selector => selector === '.calendar-scroll-region' ? region : null;
    c.day.getBoundingClientRect = () => ({
        top: 50, bottom: 94, left: 330 - region.scrollLeft, right: 374 - region.scrollLeft,
    });
    c.document.activeElement = c.document.body;
    return { ...c, region };
}

test('click return restores just the local scroller without focusing or moving the page', () => {
    const c = scrolledCalendar();
    c.activate({ detail: 1 });
    c.region.scrollLeft = 0;
    c.show();
    assert.equal(c.region.scrollLeft, 104);
    assert.equal(c.history.state.blogCalendarReturn, undefined);
    assert.equal(c.history.state.unrelated, 5);
    c.region.scrollLeft = 0;
    c.frames.shift()();
    assert.equal(c.region.scrollLeft, 104);
    assert.equal(c.document.activeElement, c.document.body);
    assert.ok(!c.day.scrolled);
});

test('cached pointer return accommodates a narrower calendar and respects new focus', () => {
    const c = scrolledCalendar();
    c.activate({ detail: 1 });
    c.region.clientWidth = 180;
    c.region.scrollLeft = 0;
    c.show(true);
    assert.ok(c.day.scrolled);
    c.document.activeElement = {};
    c.region.scrollLeft = 0;
    c.frames.shift()();
    assert.equal(c.region.scrollLeft, 0);
});

test('pointer return skips reload, changed day, hidden link and existing focus', () => {
    for (const change of [
        c => { c.navigation.type = 'reload'; },
        c => { c.day.href += 'new/'; },
        c => { c.day.getClientRects = () => []; },
        c => { c.region.clientWidth = 400; },
        c => { c.document.activeElement = {}; },
    ]) {
        const c = scrolledCalendar();
        c.activate({ detail: 1 });
        c.region.scrollLeft = 0;
        change(c);
        c.show();
        assert.equal(c.region.scrollLeft, 0);
    }
});

test('modified, cancelled and new-tab pointer clicks do not set a marker', () => {
    const c = scrolledCalendar();
    for (const options of [{ ctrlKey: true }, { metaKey: true }, { altKey: true },
        { shiftKey: true }, { defaultPrevented: true }]) {
        c.activate({ detail: 1, ...options });
        assert.equal(c.history.state.blogCalendarReturn, undefined);
    }
    c.day.target = '_blank';
    c.activate({ detail: 1 });
    assert.equal(c.history.state.blogCalendarReturn, undefined);
});

test('return reveals a vertically lost date even if the whole week fits', () => {
    const c = scrolledCalendar();
    c.region.clientWidth = 350;
    c.region.scrollLeft = 0;
    c.activate({ detail: 1 });
    c.day.getBoundingClientRect = () => ({ top: -150, bottom: -106, left: 330, right: 374 });
    c.show();
    assert.ok(c.day.scrolled);
    assert.equal(c.document.activeElement, c.document.body);
});

test('pointer outside a region, modified, cancelled and new-tab clicks do not set a return target', () => {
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
