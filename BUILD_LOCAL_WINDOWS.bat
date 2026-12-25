@echo off
chcp 65001 >nul
echo === Universel Image Converted - Capacitor Setup & Android Build ===
call npm install
if not exist android (
    call npx cap add android
)
call npx cap sync android
echo.
echo [DONE] Android project အဆင်သင့်ဖြစ်ပါပြီ!
echo Android Studio နဲ့ ဖွင့်ပြီး APK ထုတ်ရန်: npx cap open android
pause
