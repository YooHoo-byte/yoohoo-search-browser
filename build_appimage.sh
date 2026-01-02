#!/bin/bash
set -e

# 1. Clean previous build
echo "Cleaning up..."
rm -rf build dist AppDir *.AppImage

# 2. Build binary with PyInstaller
echo "Building binary with PyInstaller..."
# Ensure pyinstaller is installed
if ! command -v pyinstaller &> /dev/null; then
    pip install pyinstaller
fi

# Build command:
# --windowed: No console window
# --onedir: Folder mode (Faster build, no decompression lag)
# --name: Output name
# --add-data: Include assets folder
pyinstaller --noconsole --onedir --name "YooHooBrowser" \
    --add-data "assets:assets" \
    --hidden-import "PySide6.QtWebEngineWidgets" \
    --hidden-import "PySide6.QtWebEngineCore" \
    --hidden-import "PySide6.QtXml" \
    --hidden-import "PySide6.QtNetwork" \
    --hidden-import "PySide6.QtPrintSupport" \
    main.py

# 3. Setup AppDir structure
echo "Setting up AppDir structure..."
mkdir -p AppDir/usr/bin
mkdir -p AppDir/usr/share/icons/hicolor/256x256/apps
mkdir -p AppDir/usr/share/applications

# Copy binary and libs (Recursive for onedir)
cp -r dist/YooHooBrowser/* AppDir/usr/bin/

# Copy icon
cp assets/icons/icon.png AppDir/usr/share/icons/hicolor/256x256/apps/yoohoo-browser.png
cp assets/icons/icon.png AppDir/yoohoo-browser.png
cp assets/icons/icon.png AppDir/.DirIcon

# Copy desktop file
cp yoohoo-browser.desktop AppDir/usr/share/applications/
cp yoohoo-browser.desktop AppDir/

# 4. Create AppRun entry point
echo "Creating AppRun..."
cat > AppDir/AppRun <<EOF
#!/bin/bash
HERE="\$(dirname "\$(readlink -f "\${0}")")"
export PATH="\${HERE}/usr/bin:\${PATH}"
export LD_LIBRARY_PATH="\${HERE}/usr/lib:\${LD_LIBRARY_PATH}"
export QTWEBENGINE_DISABLE_GPU=1
exec YooHooBrowser "\$@"
EOF
chmod +x AppDir/AppRun

# 5. Download appimagetool (if not present)
APPIMAGETOOL_URL="https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage"
if [ ! -f appimagetool-x86_64.AppImage ]; then
    echo "Downloading appimagetool..."
    wget -q "$APPIMAGETOOL_URL" -O appimagetool-x86_64.AppImage
    chmod +x appimagetool-x86_64.AppImage
fi

# 6. Package into AppImage
echo "Packaging into AppImage..."
# Use ARCH=x86_64 to avoid guessing issues
ARCH=x86_64 ./appimagetool-x86_64.AppImage AppDir YooHooBrowser-x86_64.AppImage

echo "-------------------------------------------------------"
echo "Build Complete!"
echo "AppImage created: $(pwd)/YooHooBrowser-x86_64.AppImage"
echo "-------------------------------------------------------"
