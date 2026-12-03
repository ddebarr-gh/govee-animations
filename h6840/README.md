These animations are for the Govee Christmas Cone Tree Lights.  Model H6840 is the 6.1 foot version.

A few interesting discoveries:
- An 18 × 17 pixel animated GIF works well for the H6840 tree's 18 strands of 17 LEDs.
- The 10 star LEDs appear to sample pixels from column 10, rows 4–13 (using one-based indexing).
- By changing those 10 pixels to yellow whenever they would otherwise be illuminated, the star can be made yellow without a separate star control in the DIY editor.

A GIF can be imported directly into the Govee Home app using the GIF option in the DIY editor.

The following high-resolution preview shows how the animation maps onto the cone tree and star, with strand 10 facing the rear:

![Govee H6840 animation preview](govee_h6840_progressive_yellow_star_scroll_down_preview.gif)
