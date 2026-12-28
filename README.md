<div align="center">

<img src="logo.webp" height="120" alt="SRMusic logo">

# SRMusic

A hi-res music player for Android that sends your files bit-perfect to a USB DAC,<br>
tunes itself to your earphones, and sings along word by word. All in under 10 MB.

<a href="https://github.com/Sanggi18/SRMusic/releases/latest"><img src="https://img.shields.io/github/v/release/Sanggi18/SRMusic?style=flat-square&label=Download&color=435e91" alt="Latest release"></a>
<img src="https://img.shields.io/badge/Android-8.0%2B-3ddc84?style=flat-square" alt="Android 8.0 or newer">
<img src="https://img.shields.io/badge/APK-under_10_MB-435e91?style=flat-square" alt="APK under 10 MB">
<img src="https://img.shields.io/badge/Kotlin_%2B_C%2B%2B-native-7f52ff?style=flat-square" alt="Kotlin and C++">

</div>

## Download

<!-- download:start -->

| File | For | Size | Download |
|---|---|---|---|
| `arm64-v8a` | Almost every phone from recent years. Choose this one if unsure. | 6.0 MB | [Download](https://github.com/Sanggi18/SRMusic/releases/download/1.1.1/SRMusic-1.1.1-arm64-v8a.apk) |
| `armeabi-v7a` | Older 32-bit phones | 5.8 MB | [Download](https://github.com/Sanggi18/SRMusic/releases/download/1.1.1/SRMusic-1.1.1-armeabi-v7a.apk) |
| `universal` | Works on both | 10.4 MB | [Download](https://github.com/Sanggi18/SRMusic/releases/download/1.1.1/SRMusic-1.1.1-universal.apk) |

<!-- download:end -->

Or open the [release page](https://github.com/Sanggi18/SRMusic/releases/latest) to read the changelog and pick a file there.

Needs Android 8.0 or newer. SRMusic tells you when a new version is out.

## Screenshots

### Artwork styles

<p align="center">
  <a href="screenshots/artwork-styles/default.webp"><img src="screenshots/artwork-styles/default.webp" width="18%" alt="Default"></a>
  <a href="screenshots/artwork-styles/circle.webp"><img src="screenshots/artwork-styles/circle.webp" width="18%" alt="Circle"></a>
  <a href="screenshots/artwork-styles/full.webp"><img src="screenshots/artwork-styles/full.webp" width="18%" alt="Full"></a>
  <a href="screenshots/artwork-styles/shape.webp"><img src="screenshots/artwork-styles/shape.webp" width="18%" alt="Shape"></a>
  <a href="screenshots/artwork-styles/canvas.webp"><img src="screenshots/artwork-styles/canvas.webp" width="18%" alt="Canvas"></a>
  <br><sub>Default · Circle · Full · Shape · Canvas</sub>
</p>

### Player themes

<p align="center">
  <a href="screenshots/player-themes/default.webp"><img src="screenshots/player-themes/default.webp" width="15%" alt="Default"></a>
  <a href="screenshots/player-themes/color.webp"><img src="screenshots/player-themes/color.webp" width="15%" alt="Color"></a>
  <a href="screenshots/player-themes/transparent.webp"><img src="screenshots/player-themes/transparent.webp" width="15%" alt="Transparent"></a>
  <a href="screenshots/player-themes/blur.webp"><img src="screenshots/player-themes/blur.webp" width="15%" alt="Blur"></a>
  <a href="screenshots/player-themes/glow.webp"><img src="screenshots/player-themes/glow.webp" width="15%" alt="Glow"></a>
  <a href="screenshots/player-themes/mesh.webp"><img src="screenshots/player-themes/mesh.webp" width="15%" alt="Mesh"></a>
  <br><sub>Default · Color · Transparent · Blur · Glow · Mesh</sub>
</p>

### Equalizer

<p align="center">
  <a href="screenshots/equalizer/10-band.webp"><img src="screenshots/equalizer/10-band.webp" width="23%" alt="10-band"></a>
  <a href="screenshots/equalizer/parametric-autoeq.webp"><img src="screenshots/equalizer/parametric-autoeq.webp" width="23%" alt="Parametric with AutoEQ"></a>
  <br><sub>10-band · Parametric with AutoEQ</sub>
</p>

### Lyrics

<p align="center">
  <a href="screenshots/lyrics/word-by-word.webp"><img src="screenshots/lyrics/word-by-word.webp" width="23%" alt="Word by word"></a>
  <a href="screenshots/lyrics/pronunciation-furigana.webp"><img src="screenshots/lyrics/pronunciation-furigana.webp" width="23%" alt="Pronunciation and furigana"></a>
  <br><sub>Word by word · Pronunciation and furigana</sub>
</p>

### Audio

<p align="center">
  <a href="screenshots/audio/bit-perfect.webp"><img src="screenshots/audio/bit-perfect.webp" width="23%" alt="Bit-Perfect"></a>
  <a href="screenshots/audio/signal-path.webp"><img src="screenshots/audio/signal-path.webp" width="23%" alt="Signal path"></a>
  <a href="screenshots/audio/output-api.webp"><img src="screenshots/audio/output-api.webp" width="23%" alt="Output API"></a>
  <a href="screenshots/audio/spectrogram.webp"><img src="screenshots/audio/spectrogram.webp" width="23%" alt="Spectrogram"></a>
  <br><sub>Bit-Perfect · Signal path · Output API · Spectrogram</sub>
</p>

### Home and library

<p align="center">
  <a href="screenshots/home/style-1.webp"><img src="screenshots/home/style-1.webp" width="15%" alt="Home 1"></a>
  <a href="screenshots/home/style-2.webp"><img src="screenshots/home/style-2.webp" width="15%" alt="Home 2"></a>
  <a href="screenshots/home/style-3.webp"><img src="screenshots/home/style-3.webp" width="15%" alt="Home 3"></a>
  <a href="screenshots/home/style-4.webp"><img src="screenshots/home/style-4.webp" width="15%" alt="Home 4"></a>
  <a href="screenshots/library/folders.webp"><img src="screenshots/library/folders.webp" width="15%" alt="Folders"></a>
  <a href="screenshots/library/playlists.webp"><img src="screenshots/library/playlists.webp" width="15%" alt="Playlists"></a>
  <br><sub>Home 1 · Home 2 · Home 3 · Home 4 · Folders · Playlists</sub>
</p>

### Wrapped

<p align="center">
  <a href="screenshots/wrapped/guess.webp"><img src="screenshots/wrapped/guess.webp" width="15%" alt="Guess the song"></a>
  <a href="screenshots/wrapped/top-songs.webp"><img src="screenshots/wrapped/top-songs.webp" width="15%" alt="Top songs"></a>
  <a href="screenshots/wrapped/top-artist.webp"><img src="screenshots/wrapped/top-artist.webp" width="15%" alt="Top artist"></a>
  <a href="screenshots/wrapped/top-genre.webp"><img src="screenshots/wrapped/top-genre.webp" width="15%" alt="Top genre"></a>
  <a href="screenshots/wrapped/listening-style.webp"><img src="screenshots/wrapped/listening-style.webp" width="15%" alt="Listening style"></a>
  <a href="screenshots/wrapped/summary.webp"><img src="screenshots/wrapped/summary.webp" width="15%" alt="Summary"></a>
  <br><sub>Guess the song · Top songs · Top artist · Top genre · Listening style · Summary</sub>
</p>

<p align="center"><sub>Tap a picture to see it in full size.</sub></p>

## Features

### Sound
- **Bit-Perfect USB:** a native C++ driver talks straight to your DAC and skips the Android mixer.
- **Choose your output:** AAudio, OpenSL ES, AudioTrack, or USB Exclusive.
- **Plays what you own:** FLAC, ALAC, WAV, AIFF, DSD, AAC, MP3, OGG, Opus, and more.
- **Smooth from song to song:** gapless playback, crossfade, audio fade, and ReplayGain.
- **See what you hear:** a live signal path and a spectrogram of every song.

### Equalizer
- **10-band and Parametric EQ** with presets, preamp, tone control, and stereo balance.
- **AutoEQ built in:** find your earphones on squig.link, pick a target, and SRMusic does the tuning.

### Lyrics
- **Word by word,** for synced lyrics found online or stored in your files.
- **Sing in any language** with pronunciation, furigana, and translation.
- **Edit and save** lyrics right into the song.

### Look
- **Make it yours:** app theme, player theme, artwork style, seekbar, mini player, bottom tabs, and font.
- **Your own background,** from a photo or a video.
- **Four Home styles** and widgets for your home screen.

### Library
- **Wrapped and statistics:** your year in music, ready to share.
- **Tag editor, playlists, and folders,** with M3U import and export.
- **Backup and restore,** also every week by itself.
- **Sleep timer** for the last song of the day.

SRMusic plays the music on your phone. It does not stream or download songs.

## Built with

| Part | Technology |
|---|---|
| Language | Kotlin and C++ |
| Interface | [Jetpack Compose](https://developer.android.com/jetpack/compose), [Material Design 3](https://m3.material.io/) |
| Audio | [Media3 ExoPlayer](https://developer.android.com/guide/topics/media/media3), FFmpeg, [Oboe](https://github.com/google/oboe) |
| Bit-Perfect | Own C++ USB audio driver (UAC) with DSD |
| Database | [Room](https://developer.android.com/training/data-storage/room) |
| Tags | [TagLib](https://github.com/Kyant0/taglib) |
| Lyrics | [LRCLIB](https://lrclib.net), [LyricsPlus](https://github.com/ibratabian17/YouLyPlus), [Better Lyrics](https://github.com/boidushya/better-lyrics), [Zarz-LRC](https://api.zarz.moe), [LRC.red](https://lrc.red), [KuGou](https://www.kugou.com) |
| AutoEQ | [squig.link](https://squig.link/) |

Networking, image loading, and dependency injection are written by hand, which keeps the app small.

## Special thanks

- **Valleria Konigseg:** mentor, audit, testing, and UI
- **Happycat:** testing and UI
- **lark audio:** DSD logic
- **Hisbulloh:** first lyrics logic

## License

Copyright © 2026 SRMusic. All rights reserved.

Free to use, not for sale, and not open source. See [LICENSE.md](LICENSE.md).
