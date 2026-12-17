@echo off
cd /d "%~dp0"
echo Grandma's Last Garden
echo Open http://localhost:3310 in your browser after the server starts.
node server/garden-start.js
pause
