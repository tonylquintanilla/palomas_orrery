<!-- Doc-Kind: hand | Design record of the talk of Dec 23, 2026 on the orrery's i button (L-571): the legend is the list, a click selects and lights up, a double click hides, the box points at its object and stays in the plot, and the i panel shows words and sources. Rulings in Tony's words, what was tried, what the build tests first. No code. -->
# Design: the orrery's i panel, with the legend as its list (L-571)

Built on orrery 172391ad at
https://github.com/tonylquintanilla/palomas_orrery (branch main) and
website 384a3535 at
https://github.com/tonylquintanilla/tonyquintanilla.github.io (branch
main), both read live Dec 23, 2026.

    Tony's local folders: orrery
    C:\Users\tonyq\OneDrive\Desktop\python_work\palomas_orrery_for_github\
    gallery
    C:\Users\tonyq\OneDrive\Desktop\python_work\tonyquintanilla.github.io\

Written by a coordinating session (Claude Opus 5.6, no code).

## Tony's words, Dec 23

- 12:06: "an i button does exist in the orrery as an editor option. Make
  that button standard and the home of the i panel."
- 12:18: "unlike the website, each shell does not have its own selection
  option. We select them from the options menu in the GUI, but once it's
  plotted, the only way to select or deselect is from the legend. So it's
  a really different architecture."
- 13:45: "what about having the legend be the list?" One click selects:
  "it opens the hover text, and it also fills in the iPanel with the right
  information." "You can also double click it and remove the object
  completely with all its information, or you can simply deselect it
  again. Another single tap would deselect it, or you could tap something
  else and deselect the last one and select the next one."
- 13:53: "when we click on a shell, on a row in the legend, maybe we can
  highlight it ... if someone doesn't really know what a legend row refers
  to, now they see it." "Maybe we can make that boundary the plot area, so
  it never invades the legend area." "The hover text box arrow or line
  could point to that object."
- 13:59, to "Sources not listed yet": "Yes, that's a good starting point,
  and it does give us an idea of what work remains."

## The design

1. CLICK A LEGEND ROW: its object stays bright and all else dims; the row's
   name is marked; its box opens, a line running to its cross; the i panel
   holds its words and its sources.
2. CLICK IT AGAIN: all as before. Click another: the selection moves.
3. DOUBLE CLICK: the object is hidden, its box with it; its row stays, and
   a second double click brings it back. This replaces Plotly's own two:
   one click hides, a double click hides all the others. The dimming does
   the second one's work, so no button keeps it.
4. THE BOX stays inside the plot area, off the legend, at every turn of
   the view.
5. THE i BUTTON is always there. With nothing selected its panel says how
   to use the legend. A short line above the legend says it too.
6. POINTING AT A CROSS shows its hover as today and changes no selection.
7. A ROW WITH NO SOURCE LIST shows its words and "Sources not listed yet."

## Tried on test pages, on plotly.js 2.35.2, the version Tony's page loads

Earth from the orrery's own code, in a hidden Chrome; the panel itself is
not built.
- Each legend row has exactly one hover text: Earth 11 and 11, Mars 9 and
  9, Jupiter 9 and 9, all shells ticked.
- Items 1 to 4 worked. Twelve turns of the view, and the box never left
  the plot area. A click took about a tenth of a second or less.
- An info cross's own name is empty; its `legendgroup` names its row. The
  old card matched by name, one reason no shell ever had one.
- In some tests a click's redraw moved the view slightly; handing the
  camera back in the same call held it in both tests of that.
- A double click also reports its two single clicks, so the box may flash.
- A press on a cross reported nothing in that Chrome: do not build on it.

## The build tests first

A crowded field (Jupiter with its moons); a plot of many objects, for the
time to dim; an animation while it plays; a window 600 pixels high; a
page saved to work with no network.

## Not in this design

The old cards' words (`info_dictionary.py`, 182 of them) and their move:
L-571's own list, the Stars' two tables first. The Stars' and the Earth
System's pages. The saved scenes, whose page Gallery Studio rebuilds.

Record written December 2026 with Anthropic's Claude Opus 5.6.
