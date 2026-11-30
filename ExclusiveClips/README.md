# ExclusiveClips

Launching a clip in Session View stops clips playing on all other tracks, quantized to the global launch quantization so the stop lines up with the new clip's start.

- Scene launches work as expected (all clips in the scene keep playing).
- Group tracks are ignored so launching inside a group doesn't stop its siblings via the group.

This script can be used for different purposes, but my specific use case is to enable jamming with 64 clips at once, spread out accross 8 tracks while behaving like 1 track, using the standard session mode on the Push controller. 

## Install

This is an Ableton Live MIDI Remote Script: 

1. Copy the `ExclusiveClips` folder to your User Library's remote scripts folder:
   - macOS: `~/Music/Ableton/User Library/Remote Scripts/`
   - Windows: `~\Documents\Ableton\User Library\Remote Scripts\`
2. Restart Live.
3. In **Settings → Link, Tempo & MIDI**, choose `ExclusiveClips` as a Control Surface (no input/output needed).

Logs go to Live's `Log.txt` (look for "ExclusiveClips loaded").
