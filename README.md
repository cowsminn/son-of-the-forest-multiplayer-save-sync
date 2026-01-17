# Sons of the Forest Save Sync Tool

A tool for automatically monitoring and syncing your **Sons of the Forest** save files. This allows you to share your save files with friends, so they can host your game even when you're offline.

---

## Overview

The **Sons of the Forest Save Sync Tool** is designed for players who want to share their game progress with friends. By monitoring the save folder, the tool automatically creates a ZIP archive of the save files (including the save data, world thumbnail, and day information) and uploads it to a Discord webhook. This ensures that your friends can download the save file and continue playing even if you're not online to host the game.

---

## Features

- Automatically monitors the save folder for changes.
- Compresses the entire save folder (including the save data, thumbnail, and day information) into a ZIP archive.
- Sends the ZIP archive to a Discord webhook for easy sharing.
- Deletes the ZIP archive after successful upload to save disk space.
- Simple and easy-to-use interface for selecting the save folder.

---

## Requirements

### System Requirements

- **Python 3.7+**: Ensure Python is installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

### Python Dependencies

Install the required Python libraries using the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

---

## Usage

### Step 1: Set Up the Webhook URL

1. Create a Discord webhook for the channel where you want to upload the save files. Follow [this guide](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks) if you're unsure how to create a webhook.
2. Create a `.env` file in the same directory as the script and add the following line:
   ```
   WEBHOOK_URL=https://your_discord_webhook_url
   ```
   Replace `https://your_discord_webhook_url` with the actual URL of your Discord webhook.

---

### Step 2: Locate Your Save Folder

1. Navigate to your save folder for **Sons of the Forest**. The default location is:
   ```
   C:/Users/your_username/AppData/LocalLow/Endnight/SonsOfTheForest/Saves/id_number/Multiplayer
   ```
   Replace `your_username` with your Windows username and `id_number` with your Steam ID.

2. Copy the path to the `Multiplayer` folder.

---

### Step 3: Run the Script

1. Open a terminal or command prompt.
2. Navigate to the folder where the script is located:
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script:
   ```bash
   python main.py
   ```
5. A file dialog will appear. Paste the path to your `Multiplayer` folder and select it.

---

### Step 4: Share Your Save Files

- The script will monitor the selected folder for any changes.
- When a save file is updated, the script will:
  1. Compress the entire folder (including the save data, thumbnail, and day information) into a ZIP file.
  2. Upload the ZIP file to the specified Discord webhook.
  3. Delete the ZIP file after successful upload.

Your friends can then download the save file from the Discord channel and use it to host the game.

---

## Troubleshooting

### Common Issues

1. **`pip` is not recognized**:
   - Ensure Python is installed and added to your system's PATH.
   - Use `python -m ensurepip --default-pip` to install `pip`.

2. **`WEBHOOK_URL` is not set**:
   - Ensure the `.env` file exists in the same directory as the script.
   - Verify that the `WEBHOOK_URL` variable is correctly set in the `.env` file.

3. **PermissionError or FileNotFoundError**:
   - Ensure the save folder is accessible and not being used by another program.
   - Check that the script has permission to read/write files in the save folder.

---

### Notes

- The script is designed to work with the default save folder structure of **Sons of the Forest**. If your save files are located elsewhere, you can manually select the correct folder when prompted.
- The script deletes the ZIP file after it has been successfully uploaded to save disk space. If you want to keep the ZIP files, you can comment out the `os.remove(zip_file_path)` line in the `process_folder` function.


Enjoy playing **Sons of the Forest** with your friends, and never worry about losing your save progress again!