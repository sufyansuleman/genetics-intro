// Print layout for the PDF book. Quarto inserts this file before the text (see _quarto.yml).
// It replaces the chapter opening, running header, contents list and numbering of the
// orange-book template. Text and figures are not changed here.
#import "@preview/orange-book:0.7.1": appendix-state

// ---- Settings ----
#let start-right = false        // true: chapters start on a right-hand page (final book)
#let last-main-chapter = 10     // chapters after this one are A1, A2, ...
#let main-color = blue

// ---- Numbering: 0, 1 ... 10, A1, A2 ----
#let id-of(n) = if n <= last-main-chapter { str(n) } else { "A" + str(n - last-main-chapter) }
#let chapter-id(h) = {
  if h.at("label", default: none) == <sec-ch0> { "0" }
  else if h.numbering == none or appendix-state.at(h.location()) != none { none }
  else { id-of(counter(heading).at(h.location()).first()) }
}
// The template adds an "Appendices" heading. It gets no page, only a line in the contents list.
#let is-divider(h) = h.body == [Appendices]
#let chapter-of(loc) = {
  let hs = query(selector(heading.where(level: 1)).before(loc)).filter(h => not is-divider(h))
  if hs == () { none } else { hs.last() }
}
// Main sections are numbered. Repeated parts (Recap, Summary ...) are marked "unlisted"
// by filters/print.lua and are not.
#let section-id(h) = {
  if not h.outlined { return none }
  let ch = chapter-of(h.location())
  let id = if ch != none { chapter-id(ch) }
  if id == none { return none }
  let before = query(selector(heading.where(level: 2, outlined: true)).after(ch.location()).before(h.location()))
  id + "." + str(before.len())
}
#set figure(numbering: n => {
  let ch = chapter-of(here())
  let id = if ch != none { chapter-id(ch) }
  if id == none { str(n) } else { id + "." + str(n) }
})

// The bookmarks of the PDF use the heading numbering, so A1 and A2 need it as well.
#show heading.where(level: 1): set heading(numbering: (..n) => {
  if n.pos().len() == 1 { id-of(n.pos().first()) + "." } else { numbering("1.1.", ..n) }
})
#show bibliography: it => { show heading: set heading(numbering: none); it }

// "Figure 1.1." and not "Figure 1.1:"
#set figure.caption(separator: [. ])

// ---- Chapter opening ----
#show heading.where(level: 1): it => if not is-divider(it) {
  if start-right { pagebreak(to: "odd", weak: true) } else { pagebreak(weak: true) }
  for k in ("quarto-float-fig", "quarto-float-tbl", "quarto-float-lst", image, table) {
    counter(figure.where(kind: k)).update(0)
  }
  counter(math.equation).update(0)
  layout(size => move(dx: 3cm, dy: -0.5cm, align(right + top, block(
    width: 100% + 3cm, stroke: (right: none, rest: 2pt + main-color), inset: (left: 2em, rest: 1.6em),
    fill: white, radius: (left: 10pt),
    align(left, block(width: size.width, {
      set text(size: 2.2em, hyphenate: false)
      set par(justify: false)
      let id = chapter-id(it)
      if id != none [#id.#h(0.35em)]
      it.body
    })),
  ))))
  v(1.2cm, weak: true)
}

// ---- Main sections ----
#show heading.where(level: 2): it => {
  set text(size: 1.25em)
  set par(justify: false)
  block(sticky: true, above: 1.6em, below: 0.9em, {
    let id = section-id(it)
    if id != none { context place(dx: -measure(id).width - 6mm, text(fill: main-color, id)) }
    it.body
  })
}

// ---- Copyright page (back of the title page). It must come before "set page" below. ----
#[
  #set par(first-line-indent: 0pt, justify: false, spacing: 1em)
  #v(1fr)
  _Similar Yet Different: Human Genetics for Students and Researchers_

  © 2026 Sufyan Suleman. The text and figures of this book are available under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license (CC BY-NC-SA 4.0), #link("https://creativecommons.org/licenses/by-nc-sa/4.0/")[creativecommons.org/licenses/by-nc-sa/4.0]. Data from other sources keep their own terms.

  This book is for education only. It is not medical advice.
]

// ---- Running header: chapter on left pages, section on right pages ----
#let opens-chapter() = query(heading.where(level: 1)).any(h =>
  h.location().page() == here().page() and not is-divider(h))
#set page(
  header: context {
    let ch = chapter-of(here())
    if ch == none or opens-chapter() { return }
    set text(size: 10pt)
    set par(justify: false)
    let p = counter(page).get().first()
    let id = chapter-id(ch)
    let title = if id != none [Chapter #id. #ch.body] else { ch.body }
    let secs = query(selector(heading.where(level: 2)).after(ch.location()).before(here()))
    box(width: 100%, inset: (bottom: 5pt), stroke: (bottom: 0.5pt),
      if calc.odd(p) [#(if secs != () { secs.last().body } else { title }) #h(1fr) #p] else [#p #h(1fr) #strong(title)])
  },
  footer: context if opens-chapter() { align(center, text(size: 10pt, counter(page).display("1"))) },
)

// ---- Figures move to the top or bottom of a page, so they leave no gap in the text ----
#set figure(placement: auto)

// ---- Table cells are narrow, so their text is not justified or hyphenated ----
#show table: set par(justify: false)
#show table: set text(hyphenate: false)

// ---- Boxes may continue on the next page; their title stays with the text ----
#let callout(body: [], title: "", background_color: luma(230), icon: none, icon_color: black, body_background_color: white) = block(
  breakable: true, width: 100%, fill: body_background_color, radius: 2pt, clip: true,
  stroke: (paint: icon_color, thickness: 0.5pt), above: 1.2em, below: 1.2em,
  {
    block(sticky: true, width: 100%, fill: background_color, inset: 8pt, above: 0pt, below: 0pt,
      [#if icon != none [#text(icon_color, weight: 900)[#icon] ]#title])
    if body != [] {
      block(width: 100%, inset: 8pt, above: 0pt, below: 0pt, { set par(first-line-indent: 0pt, spacing: 0.8em); body })
    }
  },
)

// ---- Glossary entries: the term on its own line, the definition below it ----
#show terms.item: it => block(breakable: false, above: 0.9em, below: 0.9em, {
  set par(first-line-indent: 0pt, spacing: 0.5em)
  strong(it.term)
  block(above: 0.5em, inset: (left: 1.5em), it.description)
})

// ---- Parts have no page of their own. The name appears in the contents list. ----
#let part(title) = [#metadata(title) <part-title>]

// ---- Contents list ----
#let contents() = {
  heading(level: 1, numbering: none, outlined: false)[Contents]
  set par(first-line-indent: 0pt, justify: false)
  show link: set text(fill: black)
  let label-line(body) = block(above: 1.5em, below: 0.4em, sticky: true, strong(smallcaps(body)))
  let row(id, it, strong-row) = {
    let loc = it.location()
    set text(weight: "bold") if strong-row
    let dots = box(width: 1fr, repeat(text(weight: "regular", fill: luma(120), [.#h(3pt)])))
    grid(columns: (1.1cm, 1fr, auto), id, link(loc, it.body) + h(4pt) + dots,
      h(4pt) + link(loc, str(counter(page).at(loc).first())))
  }
  context for it in query(selector(heading.where(outlined: true)).or(<part-title>)) {
    if it.func() == metadata {
      label-line(it.value)
    } else if is-divider(it) {
      label-line(it.body)
    } else if it.level == 1 {
      block(above: 0.92em, below: 0.48em, sticky: chapter-id(it) != none, row(chapter-id(it), it, true))
    } else if it.level == 2 and section-id(it) != none {
      block(above: 0.44em, below: 0.44em, row(section-id(it), it, false))
    }
  }
}

// The contents list is printed by filters/cover.lua, after the page with the answers to the cover.

// ---- The answers to the cover: 23 small pictures with text, all on one page ----
#let cover-grid(items) = {
  set text(size: 8.5pt)
  set par(first-line-indent: 0pt, justify: false, leading: 0.5em, spacing: 0.55em)
  grid(columns: (1fr,) * 5, column-gutter: 4mm, row-gutter: 4mm, ..items)
}
