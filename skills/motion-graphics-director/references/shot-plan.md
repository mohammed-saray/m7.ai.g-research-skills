# Shot planning and quality guide

A useful motion beat specifies [start, end), source, focus, action, hold/read time, easing, transition rationale, graphics layer, audio cue, and observable acceptance. At constant 30 fps, 12 seconds = 360 frames indexed 0–359; choose cuts with frame boundaries. For a seamless periodic loop, frame N equals frame 0 in state (and appropriate velocity), so output 0..N-1. Check the actual timeline timebase, including fractional frame rates when relevant.

## Example: silent 12-second technical reel
- [0,45) frames: truthful UI hook; stable title without overlapping controls.
- [45,120): show documented cycle 2; label the WREG state.
- [120,210): documented cycle 3; highlight the RAM write.
- [210,315): documented cycle 4; hold the verified increment so viewers can read it.
- [315,360): clean hold/brand close. Source values are documented, not captured; verify them from actual execution before showing proof. Example values and version are in the PIC18 README linked below. Ensure no audio stream, or silent stream only when delivery requires it.
- 9:16 recommendation for Reels; inspect platform crop/controls and verify phone-size readability. Keep Arabic labels connected, code isolated, and text editable. Sound optional and separate; do not add it when silent is requested.

## Sources
- https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animation-basics/animation-basics.html
- https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/speed-between-keyframes/speed.html
- https://www.w3.org/TR/WCAG22/
- https://www.w3.org/TR/webvtt1/
- https://github.com/mohammed-saray/pic18-pipeline-simulator/blob/main/README.md
