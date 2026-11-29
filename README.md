<p align="center">
  <img src="logo.svg" height="128">
  <h1 align="center">SRMusic 🎵</h1>
</p>

<p align="center">
  <a href="https://github.com/Sanggi18/SRMusic" style="text-decoration:none" area-label="Android">
    <img src="https://img.shields.io/badge/Platform-Android-green.svg">
  </a>
  <a href="https://github.com/Sanggi18/SRMusic" style="text-decoration:none" area-label="Min API: 26">
    <img src="https://img.shields.io/badge/minSdkVersion-26-green.svg">
  </a>
  <a href="https://github.com/Sanggi18/SRMusic" style="text-decoration:none" area-label="Kotlin 95%">
    <img src="https://img.shields.io/badge/Kotlin-95%25-purple.svg">
  </a>
  <a href="https://github.com/Sanggi18/SRMusic" style="text-decoration:none" area-label="C++ 5%">
    <img src="https://img.shields.io/badge/C%2B%2B-5%25-blue.svg">
  </a>
  <a href="https://github.com/Sanggi18/SRMusic/releases" style="text-decoration:none" area-label="Size 5.5 MB">
    <img src="https://img.shields.io/badge/Size-5.5_MB-blue.svg">
  </a>
</p>

<p align="center">
  <strong>A lightweight hi-res music player for Android</strong><br>
  Bit-perfect to your USB DAC, 5.5 MB, no gimmicks.
</p>

---

## Download

Get it from the [GitHub Releases](https://github.com/Sanggi18/SRMusic/releases).

---

## 🎵 Audio

Send pure, untouched audio straight to your external USB DAC, or switch between AAudio, OpenSL ES, and AudioTrack with Stereo Balance and Spectrogram inspection.

![Audio](screenshots/audio.webp)

## 🎚️ Parametric EQ & Live Squiglink AutoEQ

Tune your IEMs or headphones with a 10-Band EQ, precision Parametric EQ, or pull real Squiglink measurements and fit target curves right inside SRMusic.

![Parametric EQ](screenshots/parametric-eq.webp)

## 📝 Word-by-Word Synced Lyrics & File Embed

Automatic online lyrics with syllable-level sync, multi-line view, pronunciation guides, Japanese furigana, translations, and one-tap embed straight to your song files.

![Lyrics](screenshots/lyrics.webp)

## 🎨 Handcrafted UI. Zero AI-Slop Design.

Clean Material You home feed, smart folder browser, and effortless navigation — thoughtfully designed for fast one-handed music listening.

![UI](screenshots/ui.webp)

## 🖼️ Player Themes

Six handcrafted visual atmospheres that adapt to your album art — from pure minimal to dynamic glow and mesh gradients.

![Player Themes](screenshots/themes.webp)

## 🖼️ Artwork Styles

Switch between classic rounded, circular, edge-to-edge full cover, or expressive organic shapes.

![Artwork Styles](screenshots/artwork-styles.webp)

## 🎛️ Playback Controls

Pick your favorite control layout — from clean classic buttons to bold Material 3 Expressive pills.

![Playback Controls](screenshots/playback-controls.webp)

## 📊 Progress Bar Styles

Seven distinct seekbar styles including animated Wave, real audio Waveform, Capsule, Material 3, and New Bar.

![Progress Bar Styles](screenshots/progress-bar.webp)

---

## 📦 Included Features

- Bit-Perfect (C++ Native) — USB Exclusive output
- Audio Output: AAudio, OpenSL ES, AudioTrack, USB Exclusive
- FLAC, DSD, WAV, ALAC, AIFF, AAC, MP3, OGG, Opus
- Stereo Balance
- 10-Band Equalizer + Parametric EQ
- AutoEQ straight from Squiglink, inside the app
- Lyrics Viewer + Editor, online synced lyrics, word-by-word (syllable), multi-line
- Show Pronunciation, Furigana, Translate — embed & save to song files
- Custom App Theme, Now Playing Style, Background Style (photo or video)
- Custom Mini Player & Bottom Tabs, Custom Font, Customize Layout
- No AI Slop Design

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| **Language** | Kotlin 95% + C++ 5% |
| **UI Framework** | [Jetpack Compose](https://developer.android.com/jetpack/compose) |
| **Design System** | [Material Design 3](https://m3.material.io/) |
| **Audio Engine** | [Media3 ExoPlayer](https://developer.android.com/guide/topics/media/media3) 1.11.1 + FFmpeg + [Oboe](https://github.com/google/oboe) (AAudio / OpenSL ES) |
| **Bit-Perfect** | Native C++ USB audio (UAC), DSD |
| **Architecture** | Clean Architecture, MVVM-MVI |
| **DI** | Manual DI (no Hilt / Koin / Dagger) |
| **Database** | [Room](https://developer.android.com/training/data-storage/room) 2.8.5 |
| **Networking** | HttpURLConnection (hand-rolled, no OkHttp) |
| **Image Loading** | Hand-rolled (no Coil / Glide) |
| **Async** | Kotlin Coroutines & Flow |
| **Metadata** | [TagLib](https://github.com/Kyant0/taglib) (read + write tags) |
| **Lyrics** | LRCLIB, LyricsPlus, BetterLyrics |
| **AutoEq** | [squig.link](https://squig.link/) |

---

## 📱 Requirements

- Android 8.0 (API 26) or higher
- Under 100 MB RAM, under 50 MB installed — 5.5 MB APK (arm64) / 5.1 MB (armv7)

---

## 🙏 Special Thanks

- **Valleria Konigseg** — mentor, audit, tester, and UI
- **Happycat** — tester, and UI
- **lark audio** — DSD logic
- **Hisbulloh** — first lyrics logic

---

## 📄 License

Closed source for now.

---

> SRMusic is a local music player. It doesn't support music downloading or online music streaming.
