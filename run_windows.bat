@echo off
title Web Scraping Dataset Project
py -m pip install -r requirements.txt
py scraper.py --pages 3
echo.
echo Finished. Check the data folder.
pause
