# Course factory design language

The home page opens like a visit to a small workshop. A wide photograph sits beside the pitch and the install command. A gallery lets you pick a course by subject. An illustrated course map introduces the way the skills teach.

A preset page pairs a cover image with a short introduction. Below the cover it lists the course's chapters with a button that opens the course. A "How it was built" panel follows on its own surface. Every page of an opened course links back to the gallery.

## Colour and surfaces

The default style and the eight style presets in `styles/` supply the colours, fonts and reading density in both colour schemes. Use background for the reading surface and surface for the cover, command, install prompt and "How it was built" panel. Accent marks links, focus, primary actions and data. Text and links must reach 4.5:1 on their preset surfaces. Put text beside artwork on a solid fill.

Separate sections with space and a change of fill. Use a 20 px inner radius for hero art and 8 px inset on large screens, giving the surrounding corner a 28 px radius. Use 12 px for gallery thumbnails and an inset neutral 1 px image outline. Reserve neutral rules for tables and section boundaries, and a fine layered shadow for controls. Coloured border lines and accent stripes stay out of the layout.

## Type and rhythm

| Role | Size | Treatment |
|---|---|---|
| Home display | 35 to 72 px | Default heading, 750, 1.02 line height |
| Chapter display | 34 to 62 px | Preset heading, 700, 1.05 line height |
| Section heading | 27 to 46 px | Body family, bold |
| Reading | 16 to 18 px | Body family, 1.6 line height |
| Controls and notes | 13 to 15 px | Body family |
| Commands and code | 12 to 14 px | Preset code font |

Use the preset serif only on the cover title. Balance short headings and use pretty wrapping on paragraphs. Align numeric table cells with tabular figures. Use a 72 rem frame with 22 to 72 px minimum gutters. Home sections have 48 to 88 px gaps. Preset pages use their density token to set the gaps after the cover.

## Pictures and interaction

Use tactile cover art with subjects that belong to each field, and keep it distinct from the visuals that teach. Crop at the center and ship 390 and 1280 px WebP variants. The cover loads first. Images farther down the page load as they come into view. Gallery thumbnails reuse the small covers.

Use 150 ms ease-out feedback for links and controls. The cover copy and image enter once with a short stagger. The gallery arrow moves a few pixels on hover, and its image zooms slightly inside a fixed crop. Keep the "How it was built" sections native disclosures and support visible keyboard focus. Reduced motion removes animation and transitions.
