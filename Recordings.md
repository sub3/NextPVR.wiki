# Recordings

The Recordings screen lets you watch and manage your recorded content. For scheduling new recordings see [Recording Schedule](Recording-Schedule).

## Views

| View | Contents |
|---|---|
| **Ready Recordings** | All recordings available to watch |
| **What's New** | Shows recorded recently |

## Recording Details Popup

Selecting a recording opens the Recording Details popup. Available actions depend on the recording's status:

| Action | Description |
|---|---|
| **Play** | Play from the beginning. Only shown if a video file exists. |
| **Resume** | Resume from where you previously stopped. |
| **Unwatch** | Clears the resume position. |
| **Delete** | Remove the recording from the list and delete the video file. |
| **Finds All** | Show all similar programmes across the guide. |
| **Archive** | Move the recording to an archive location. Only shown if multiple recording directories are [configured](Additional-Setup#live-tv-and-recording-defaults). |
| **Close** | Close the popup. |

## Show Art

The Recordings screen can display TV show artwork. See [Additional Setup](Additional-Setup) for configuration details.

## Recording Flags

The coloured remote control buttons toggle per-recording flags, useful in multi-user households for tracking who has watched what.

| Flag | Keyboard | Remote | Roku | Android |
|---|---|---|---|---|
| Red | Alt-R | Red | Long 🆗 🔽 🆗 | Long 2️⃣ |
| Green | Alt-G | Green | Long 🆗 🔽 ▶️ 🆗 | Long 5️⃣ |
| Yellow | Alt-Y | Yellow | Long 🆗 🔽 ▶️▶️ 🆗 | Long 8️⃣ |
| Blue | Alt-B | Blue | Long 🆗 🔽 ◀️ 🆗 | Long 0️⃣ |

## Archive Recording

The Archive popup lets you move a recording to a different folder, drive, or network share. Recording directories are configured under [Additional Setup](Additional-Setup#live-tv-and-recording-defaults).

## Keyboard and Remote Control Shortcuts

### In the Recordings list

| Action | Keyboard | Remote | Roku | Android |
|---|---|---|---|---|
| Play selected recording | Ctrl-P | ⏯️ | | |
| Toggle sort mode | Ctrl-S | ⏹️ | Long ⏯️ | |
| Jump to 0–90% of list | 0–9 | 0–9 | | |
| Show hidden menu bar | Home | Info/Menu | | |

### While playing a recording

| Action | Keyboard | Remote | Roku | Android |
|---|---|---|---|---|
| Play / Resume | Space, Ctrl-P | ⏯️ | | |
| Pause | Space, Ctrl-Q | ⏸️ | ⏯️ | ⏯️ |
| Stop and return to menu | S, Ctrl-S | ⏹️ | 🔙 | |
| Fast-forward | F, Ctrl-F | ⏩ | Long ▶️ (TS only) | N/A |
| Rewind | R, Ctrl-R | ⏪ | N/A | |
| Skip forward (60 s default) | Ctrl-→ | ⏭️ | ▶️ | ▶️ |
| Skip back (30 s default) | Ctrl-← | ⏮️ | ◀️ | ◀️ |
| Short skip forward (10 s) | → | ⏩ | Long ▶️ | Long ▶️ |
| Short skip back (10 s) | ← | ⏪ | Long ◀️ | Long ◀️ |
| Skip xx min/sec | number + Ctrl-← | number + ⏭️ | Number menu + skip | Number + |
| Show info bar and timeline | Ctrl-B | Info/Menu | 🆗 | 🆗 or ℹ️ |
| Show EPG Overlay | F1 | | N/A | Long 1️⃣ |
| Toggle aspect ratio | F7 | | N/A | N/A |

Skip sizes and units are configurable in `config.xml` under the `Playback` section. The FF/RW behaviour setting also affects which operation is performed for the FF/RW/Left/Right keys — see [Advanced Setup](Advanced-Setup).
