// Ikony okien nie maja zasmiecac listy przedmiotow
RecipeViewerEvents.removeEntries('item', e => e.remove(/kubejs:ui_.*/))
