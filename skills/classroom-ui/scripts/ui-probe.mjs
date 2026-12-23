// Use with an existing Playwright Page/Frame. No navigation, writes or injected listeners.
export async function measureUI(surface, targets) {
  return surface.evaluate(entries => {
    const root = document.documentElement
    const vv = window.visualViewport
    const viewport = {
      width: root.clientWidth, height: root.clientHeight,
      visualWidth: vv?.width ?? innerWidth, visualHeight: vv?.height ?? innerHeight,
      visualScale: vv?.scale ?? null,
      overflowX: Math.max(0, root.scrollWidth - root.clientWidth),
      scrollX: window.scrollX, scrollY: window.scrollY
    }
    function measure(selector) {
      const nodes = document.querySelectorAll(selector)
      if (nodes.length !== 1) return { status: nodes.length ? 'multiple' : 'missing', count: nodes.length }
      const el = nodes[0]
      const { x, y, width, height } = el.getBoundingClientRect()
      const parentWidth = el.parentElement?.clientWidth
      const dx = Math.min(4, width / 4), dy = Math.min(4, height / 4)
      const mx = width / 2, my = height / 2
      const points = { center: [mx, my], left: [dx, my], right: [width - dx, my],
        top: [mx, dy], bottom: [mx, height - dy] }
      const visible = width > 0 && height > 0 && getComputedStyle(el).visibility === 'visible'
        && (typeof el.checkVisibility !== 'function' || el.checkVisibility({ checkOpacity: true }))
      const hits = Object.fromEntries(Object.entries(points).map(([name, [u, v]]) => {
        const top = visible && document.elementFromPoint(x + u, y + v)
        return [name, top ? el.contains(top) : null]
      }))
      return { status: visible ? 'measured' : 'hidden', x, y, width, height,
        parentWidth, widthRatio: parentWidth ? width / parentWidth : null,
        overflowX: Math.max(0, el.scrollWidth - el.clientWidth),
        overflowY: Math.max(0, el.scrollHeight - el.clientHeight), hits }
    }
    return { viewport, items: Object.fromEntries(entries.map(([k, s]) => [k, measure(s)])) }
  }, Object.entries(targets))
}

export function compareUI(before, after, stableKeys = Object.keys(before.items), tolerance = 1) {
  if (!Number.isFinite(tolerance) || tolerance < 0) throw new RangeError('Expected a nonnegative tolerance')
  const findings = []
  let maxDelta = null
  for (const key of stableKeys) {
    const a = before.items[key], b = after.items[key]
    if (a?.status !== 'measured' || b?.status !== 'measured') {
      findings.push({ key, before: a?.status ?? 'unknown', after: b?.status ?? 'unknown' })
      continue
    }
    for (const prop of ['x', 'y', 'width', 'height']) {
      const delta = b[prop] - a[prop]
      maxDelta = Math.max(maxDelta ?? 0, Math.abs(delta))
      if (Math.abs(delta) > tolerance) findings.push({ key, prop, delta })
    }
  }
  return { maxDelta, findings }
}
