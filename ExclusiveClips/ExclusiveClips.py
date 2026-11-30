from _Framework.ControlSurface import ControlSurface


class ExclusiveClips(ControlSurface):
    """
    When a clip is launched in Session View, all clips playing on other tracks
    are stopped. Stops use the global launch quantization, so they happen on the
    same beat/bar boundary as the new clip starts.
    """

    def __init__(self, c_instance):
        super(ExclusiveClips, self).__init__(c_instance)
        self._track_listeners = []
        self._pending = False
        self.song().add_tracks_listener(self._on_tracks_changed)
        self._on_tracks_changed()
        self.log_message("ExclusiveClips loaded")

    def disconnect(self):
        self._remove_track_listeners()
        if self.song().tracks_has_listener(self._on_tracks_changed):
            self.song().remove_tracks_listener(self._on_tracks_changed)
        super(ExclusiveClips, self).disconnect()

    def _on_tracks_changed(self):
        self._remove_track_listeners()
        for track in self.song().tracks:
            if track.is_foldable:
                continue

            def listener(t=track):
                self._on_fired_slot_changed(t)

            track.add_fired_slot_index_listener(listener)
            self._track_listeners.append((track, listener))

    def _remove_track_listeners(self):
        for track, listener in self._track_listeners:
            try:
                if track.fired_slot_index_has_listener(listener):
                    track.remove_fired_slot_index_listener(listener)
            except Exception:
                pass  # track was deleted
        self._track_listeners = []

    def _on_fired_slot_changed(self, track):
        if track.fired_slot_index < 0 or self._pending:
            return
        # Live forbids changing the song from inside a listener callback, and
        # deferring lets a whole scene launch register before we act on it.
        self._pending = True
        self.schedule_message(1, self._stop_other_tracks)

    def _stop_other_tracks(self):
        self._pending = False
        for track in self.song().tracks:
            if track.is_foldable:
                continue
            # Leave tracks that just had a clip launched (incl. scene launches)
            # and tracks that aren't playing anything.
            if track.fired_slot_index == -1 and track.playing_slot_index >= 0:
                track.stop_all_clips()
