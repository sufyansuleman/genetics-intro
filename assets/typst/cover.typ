// Cover of the EPUB, in the design of the PDF title page. After a change, run
//   quarto typst compile --ppi 72 assets/typst/cover.typ assets/cover.png
#set page(width: 1600pt, height: 2560pt, margin: 0pt)
#set text(font: "Libertinus Serif", fill: black)
#align(center + horizon, block(width: 100%, fill: rgb("#B2D4F2"), inset: (y: 190pt), {
  set par(spacing: 90pt)
  text(size: 142pt, weight: "bold")[Similar Yet Different]
  parbreak()
  text(size: 78pt)[An Introduction to Human Genetics]
  parbreak()
  text(size: 100pt, weight: "bold")[Sufyan Suleman]
}))
