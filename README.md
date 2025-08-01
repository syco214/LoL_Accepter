# League of Legends Auto Accept Tool

This Python application automatically detects and clicks the "ACCEPT!" button in League of Legends games, ensuring you never miss a match.

## Features

- 🔍 **Automatic Detection**: Uses OpenCV to detect the accept button
- ⚡ **Continuous Operation**: Runs continuously, checking every 1 second
- 🎯 **Smart Clicking**: Clicks the accept button when found
- 🛡️ **Error Handling**: Robust error handling and recovery
- 🎮 **Gaming Optimized**: Disabled failsafe for gaming use
- 🖥️ **Multi-Monitor Support**: Works on all monitors automatically
- 🚀 **Performance Optimized**: Minimal logging for better performance

## Requirements

- Python 3.7+
- Windows 10/11
- League of Legends client

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python auto_accept.py
   ```

## Building Executable

To create a standalone `.exe` file:

1. **Install PyInstaller:**
   ```bash
   pip install pyinstaller
   ```

2. **Build the executable:**
   ```bash
   python build_exe.py
   ```

3. **Run the executable:**
   ```bash
   dist/LeagueAutoAccept.exe
   ```

## Usage

1. **Start League of Legends** and queue for a game
2. **Run the auto-accept tool** (either Python script or executable)
3. **The tool will automatically:**
   - Scan your screen every second
   - Detect the accept button using color recognition
   - Click the button when found
   - Display console logs of all activities
4. **Press Ctrl+C** to stop the application

## How It Works

The application uses OpenCV and mss to detect the League of Legends accept button:

1. **Multi-Monitor Capture**: Captures the full virtual screen (all monitors)
2. **Template Matching**: Uses OpenCV to find your accept.png image
3. **Coordinate Conversion**: Converts virtual screen coordinates to actual screen coordinates
4. **Smart Clicking**: Clicks the center of detected buttons
5. **Performance Optimized**: Minimal logging for better performance

## Console Output

The application provides minimal logging for better performance:

```
✅ Loaded accept.png successfully
League Auto Accept started
Press Ctrl+C to stop
✅ Accepted game! Total accepts: 1
✅ Accept successful!
✅ Accepted game! Total accepts: 2
✅ Accept successful!
```

## Safety Features

- **Cooldown Period**: 2-second minimum between accept attempts
- **Error Recovery**: Continues running even if clicks fail
- **Graceful Shutdown**: Clean exit with Ctrl+C
- **Logging**: All activities are logged to both console and file

## Troubleshooting

**If the tool doesn't detect the accept button:**

1. **Check League of Legends resolution**: The tool works best with standard resolutions
2. **Ensure League is in focus**: The tool needs to capture the League window
3. **Check lighting**: Very bright or dark screens may affect detection
4. **Update League**: Make sure you're using the latest League client

**For multi-monitor setups:**

1. **Check League window**: Make sure League is visible and not minimized
2. **Monitor arrangement**: The tool works with any monitor arrangement (extended, mirrored, etc.)
3. **Window focus**: League doesn't need to be the active window, just visible

**If the tool clicks but doesn't accept:**

1. **Check League window focus**: League must be the active window
2. **Verify game state**: Make sure you're actually in queue
3. **Check for overlays**: Other applications might interfere

## Notes

- The tool runs continuously until manually stopped
- It will keep trying to accept games as long as it's running
- No reset is needed - it automatically continues after each accept
- All activities are logged to `auto_accept.log` file

## Legal Notice

This tool is for personal use only. Please ensure you comply with Riot Games' Terms of Service when using this application. 