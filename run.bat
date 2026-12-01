@echo off
cd /d "%~dp0"
javac --release 17 -encoding UTF-8 -d out src/Main.java src/ErrorEntry.java src/ErrorStorage.java
if errorlevel 1 (
    echo Compilation failed. Check that JDK 17 or newer is installed and javac is on PATH.
    pause
    exit /b 1
)
java -cp out Main
pause
