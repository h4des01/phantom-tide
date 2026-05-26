import os
import pygame


SOUND_EXTENSIONS = (".wav", ".ogg", ".mp3", ".flac", ".m4a")


class AudioManager:
    def __init__(self):
        self.enabled = False
        self.sounds = {}
        self.ambience_channel = None
        self.paranoia_channel = None
        self.footstep_channel = None
        self.death_played = False
        self._init_mixer()
        if self.enabled:
            self._load_sounds()

    def _init_mixer(self):
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            pygame.mixer.set_num_channels(12)
            self.enabled = True
        except pygame.error:
            self.enabled = False

    def _sound_dirs(self):
        base_dir = os.path.dirname(__file__)
        return [
            os.path.join(base_dir, "sound efex"),
            os.path.join(base_dir, "assets", "sounds"),
        ]

    def _find_sound(self, key):
        for sound_dir in self._sound_dirs():
            if not os.path.isdir(sound_dir):
                continue
            for filename in os.listdir(sound_dir):
                name, ext = os.path.splitext(filename)
                if ext.lower() in SOUND_EXTENSIONS and key in name.lower():
                    return os.path.join(sound_dir, filename)
        return None

    def _load_sounds(self):
        for key in ("ambience", "paranoia", "success", "death", "footsteps"):
            path = self._find_sound(key)
            if not path:
                continue
            try:
                self.sounds[key] = pygame.mixer.Sound(path)
            except pygame.error:
                pass

        self._set_base_volumes()

    def _set_base_volumes(self):
        if "ambience" in self.sounds:
            self.sounds["ambience"].set_volume(0.38)
        if "paranoia" in self.sounds:
            self.sounds["paranoia"].set_volume(0.0)
        if "success" in self.sounds:
            self.sounds["success"].set_volume(0.75)
        if "death" in self.sounds:
            self.sounds["death"].set_volume(0.85)
        if "footsteps" in self.sounds:
            self.sounds["footsteps"].set_volume(0.42)

    def start_ambience(self):
        if not self.enabled or "ambience" not in self.sounds:
            return
        if not self.ambience_channel or not self.ambience_channel.get_busy():
            self.ambience_channel = self.sounds["ambience"].play(loops=-1, fade_ms=800)

    def update_paranoia(self, detection):
        if not self.enabled or "paranoia" not in self.sounds:
            return

        if detection > 1:
            if not self.paranoia_channel or not self.paranoia_channel.get_busy():
                self.paranoia_channel = self.sounds["paranoia"].play(loops=-1, fade_ms=120)
            volume = min(1.0, 0.22 + (detection / 100) * 1.35)
            self.paranoia_channel.set_volume(volume)
        elif self.paranoia_channel and self.paranoia_channel.get_busy():
            self.paranoia_channel.fadeout(350)

    def update_footsteps(self, moving):
        if not self.enabled or "footsteps" not in self.sounds:
            return

        if moving:
            if not self.footstep_channel or not self.footstep_channel.get_busy():
                self.footstep_channel = self.sounds["footsteps"].play(loops=-1, fade_ms=80)
        elif self.footstep_channel and self.footstep_channel.get_busy():
            self.footstep_channel.fadeout(120)

    def play_success(self):
        self._play_once("success")

    def play_death(self):
        if self.death_played:
            return
        self.death_played = True
        self._play_once("death")

    def reset_death(self):
        self.death_played = False

    def stop_action_loops(self):
        if self.paranoia_channel and self.paranoia_channel.get_busy():
            self.paranoia_channel.fadeout(250)
        if self.footstep_channel and self.footstep_channel.get_busy():
            self.footstep_channel.fadeout(120)

    def _play_once(self, key):
        if not self.enabled or key not in self.sounds:
            return
        self.sounds[key].play()
