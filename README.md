# Screenshot Diff · BlinkDelta

**Spot the pixels that moved.** Compare two equal-size screenshots and export a highlight map of the changes.

[Download ZIP](https://github.com/vbqu/screenshot-diff/archive/refs/heads/main.zip) · [MIT](LICENSE) · Built by [vbqu](https://github.com/vbqu)

![BlinkDelta in a Chromium browser](preview.png)

## Quick start

Extract the ZIP and open **index.html** in a modern browser. All processing happens locally. The app has no external dependencies and makes no network requests. Reloading resets the workspace.

Choose two PNG, JPEG or WebP images. View before, after or changes. The export always contains the highlighted comparison, even while previewing an original.

A pixel changes when any decoded RGBA channel differs by more than the threshold. This is a raw comparison. It does not align screenshots or distinguish antialiasing. Images must match in size and stay within 10 megapixels and 8192 pixels per side. Large inputs can slow the tab.

## Optional Windows setup

Run **Install.cmd** from the extracted folder to install for the current user. Setup copies the page into `%LOCALAPPDATA%\Programs\BlinkDelta` and adds a Start menu launcher. To uninstall, delete that folder and `%APPDATA%\Microsoft\Windows\Start Menu\Programs\BlinkDelta.cmd`.

## Development

Edit **index.html** directly. To run the offline browser tests, use Python 3.10+ and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the preview or `CHROMIUM` to specify a local browser executable.
