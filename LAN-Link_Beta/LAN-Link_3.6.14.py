#!/usr/bin/env python3
"""
LAN-Link V3.6.14 - Direct P2P File Share & Private Messaging Edition (Optional Encryption)

Run it from Thonny (F5) or with: python LAN-Link_3.6.14.py
Requires tkinter (included with Thonny; Debian and Ubuntu: sudo apt install python3-tk, Arch: sudo pacman -S tk)
Optional modules (LAN-Link can install them for you: Add-ons on the first screen):
    cryptography - host and join encrypted rooms
    opencv-python - the camera: pictures, and video in lives and calls
    pynput       - the eject key also works while another window is in front
    pillow       - screenshots, pictures of the whiteboard, pasting pictures, and previews for JPG (PNG and GIF work without it)

New in V3.6.14:
    Games    - a Play button in group chats. Only the members can see, join or watch the game, and everything
               about it stays in that group chat

New in V3.6.13:
    Add-ons  - Install repairs a camera add-on that is there but can't be loaded, such as Arch's own one after
               half an update. The working copy goes in your own folder and is used first

New in V3.6.12:
    Add-ons  - on Arch Linux encryption, pictures, camera and keys install in your own folder, without a system
               update. An add-on or camera that doesn't work now says the real reason. No more errors in Thonny after closing

New in V3.6.11:
    Files    - choosing and saving files uses your own system's file window, on Linux too. Showing a download
               opens your own file manager with that file selected

New in V3.6.10:
    Voice    - push to talk turns your microphone off completely when you let go of the key, also when the
               window loses focus or Windows doesn't say that the key is up

New in V3.6.9:
    Add-ons  - every add-on installs on Arch Linux too (also Manjaro and EndeavourOS). If you have to type a
               command yourself, it is the right one for your system, and a click copies it

New in V3.6.8:
    Hosting  - in the Host Console every live and call has a number and shows its own traffic. Optimise one
               (voice only) or shut it down, and everybody in it is told

New in V3.6.7:
    Live     - Lives in the menu: create one with a name of its own, or pick one from the list
    Hosting  - a Host Console with every live, whose computer carries it, what goes in and out of yours,
               limits for that, and the modes normal, voice only and off. Settings has a button for it

New in V3.6.6:
    Live     - several lives at the same time, and your camera in them
    Calls    - call somebody from a private chat, or everybody in a group chat, with sound and video
    Network  - sound and video run through the computer of whoever started the live or call, not through the host's

New in V3.6.5:
    Files    - Files in the menu: your transfers, which can be dismissed, and every file you can download

New in V3.6.4:
    Together - a move in a game may take 1 minute, or you lose. Turn it off for your own games in Settings
    Files    - play MP3s in the chat, like a voice message
    Hosting  - warn people, with a count that only operators see. Turn the whiteboard off, or ban somebody
               from it. Room control is now called Server Settings, under Settings and extras

New in V3.6.3:
    Window   - pop out the chat into a small window that stays on top, and a menu in clear groups

New in V3.6.2:
    Voice    - steady hums and tones, such as a fan or mains buzz, are taken out of your voice in the live.
               The switch is in the live window. Settings has push to talk, with a key of your own

New in V3.6.1:
    Voice    - the microphone and all sound work on Linux without extra programs, and a sound test in the live
    Add-ons  - the Linux packages LAN-Link can use are on the Add-ons page

New in V3.6.0:
    Live     - speak live to the room. Others join from the chat and listen until they are unmuted
    Drawing  - a whiteboard of your own next to the shared one, writing on both, and sending a picture of them
    Chat     - delete messages in group chats
    Together - pool with new physics: the balls bounce off each other much more, and visibly roll

New in V3.5.2:
    Together - snake is a game for one: only your own board, and others can press Watch in the chat

New in V3.5.1:
    Chat     - emojis, files, pictures and voice messages in group chats
    Together - snake, more lifelike pool with spin, and right-click a name > Play for every game

New in V3.5.0:
    Chat     - group chats inside a room, and a switch that hides routine system messages
    Together - pong and pool
    Hosting  - room settings change quietly. The scoreboard and points are gone

New in V3.4.0:
    Hosting  - Room control: see and choose who is an operator, and who can start games, pin
               messages, share files and more, for the whole room or for one person. Easy unpin

New in V3.3.0:
    Add-ons  - install encryption, screenshots, the camera and the eject key helper from inside
               LAN-Link, with no restart

New in V3.2.0:
    Pictures - take one with the camera or send a file. It shows in the chat, and a click opens it large.
               Pasted pictures and screenshots now show the same way

New in V3.1.1:
    Voice    - choose your microphone, with a live level bar and a test; a new recorder

New in V3.1.0:
    Games    - create a game of chess, blackjack, tic-tac-toe or Connect Four that others can join
               (chess and blackjack can also be watched), draw and guess
    Chat     - voice messages, private chat windows, nudges, name colours, ignoring people, scheduled messages
    Together - shared to-do list, a timer everyone can see, screenshots, pasting pictures
    Window   - make your own theme
    Hosting  - a room can remember its rules, bans and to-do list

New in V3.0.0:
    Chat     - live member list, replies, editing, deleting, reactions, polls, pinned messages,
               typing indicator, multi-line messages, code blocks, links, search, reminders
    Files    - several files or whole folders at once, picture previews, progress and speed,
               cancel and resume, SHA-256 check, downloads go straight to disk
    Together - shared whiteboard, tic-tac-toe, dice and other small games
    Window   - 7 themes for the whole app, settings that are remembered, pop-up notifications
    Hosting  - slow mode, word filter, user limit, welcome text, earlier messages for new joiners
    Safety   - automatic reconnect, flood and password-guessing protection, and one slow
               computer can no longer freeze the room

Everyone in a room needs V3.6.6 or newer.
"""

import sys
import array
import base64
import collections
import colorsys
import ctypes
import difflib
import hmac
import importlib
import importlib.util
import site
import uuid
import socket
import threading
import queue
import json
import math
import operator
import time
import smtplib
import secrets
import os
import re
import shutil
import tempfile
import wave
import zipfile
import zlib
import webbrowser
import ipaddress
import subprocess
import glob
import hashlib
import io
import struct
import traceback
from email.message import EmailMessage
from urllib.parse import quote, unquote_to_bytes
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, simpledialog, filedialog, colorchooser
from tkinter import font as tkfont

try:
    from pynput import keyboard as pynput_keyboard
    HAS_PYNPUT = True
except Exception:  # ImportError, or backend errors (no display, missing Xlib, etc.)
    pynput_keyboard = None
    HAS_PYNPUT = False


def _import_crypto():
    from cryptography.exceptions import InvalidSignature, InvalidTag
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
    from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return dict(locals())


InvalidSignature = InvalidTag = hashes = serialization = Ed25519PrivateKey = Ed25519PublicKey = None
X25519PrivateKey = X25519PublicKey = ChaCha20Poly1305 = HKDF = None
try:
    globals().update(_import_crypto())
    HAS_CRYPTO = True
except ImportError:
    HAS_CRYPTO = False

VERSION = "V3.6.14"
PROTOCOL = "V3.6.6"            # rooms and members with the same protocol work together
DISCOVERY_PORT = 54545
PORT_POOL_START = 5000
PORT_POOL_MAX_INITIAL = 5500
_dynamic_port_ceiling = PORT_POOL_MAX_INITIAL

MAX_MESSAGE_LEN = 4000        # characters in one chat message
MAX_LINE_LEN = 900_000        # characters in one line of the network protocol
MAX_THUMB_B64 = 90_000        # size of an image preview
MAX_STORED_MESSAGES = 500     # messages the server remembers for replies, edits and reactions
MAX_BOARD_POINTS = 60_000     # points the server remembers on the whiteboard
HEARTBEAT_SECONDS = 20
DEAD_AFTER_SECONDS = 75

SECONDS_IN = {"s": 1, "m": 60, "h": 3600, "": 60}
GAME_NAMES = {"ttt": "Tic-tac-toe", "c4": "Connect Four"}
NAME_COLOURS = {     # name -> (on light themes, on dark themes)
    "red": ("#C62828", "#FF8A80"), "orange": ("#B45309", "#FFB05C"), "yellow": ("#8A6D00", "#FFE066"),
    "green": ("#2E7D32", "#7EE08A"), "teal": ("#00695C", "#5FE0C6"), "blue": ("#1565C0", "#7CB7FF"),
    "purple": ("#6A1BB1", "#C79BFF"), "pink": ("#AD1457", "#FF8FB8"),
}
TABLE_GAMES = {"chess": ("Chess", 2), "blackjack": ("Blackjack", 6), "pong": ("Pong", 2), "pool": ("Pool", 2), "snake": ("Snake", 1), "ttt": ("Tic-tac-toe", 2), "c4": ("Connect Four", 2)}
SKETCH_SECONDS = 80
SKETCH_WORDS = (
    "apple airplane anchor ant backpack balloon banana basketball bee bicycle bird boat book bottle bridge bus butterfly "
    "cactus cake camel camera candle car carrot castle cat chair cheese cherry clock cloud computer cookie crab crown cup "
    "dinosaur dog dolphin donut door dragon drum duck ear elephant envelope eye feather fire fish flag flower fork frog "
    "ghost giraffe glasses grapes guitar hammer hat headphones heart helicopter horse house igloo island jellyfish kangaroo "
    "key keyboard kite ladder lamp leaf lighthouse lightning lion lollipop map microphone monkey moon mountain mouse "
    "mushroom necklace octopus owl paintbrush panda parachute pencil penguin piano pineapple pirate pizza planet popcorn "
    "pumpkin rabbit rainbow robot rocket rollercoaster sandwich scissors shark sheep shoe skateboard skeleton snail snake "
    "snowman spider spoon star strawberry submarine sun sunflower sword table teapot telephone television tent tiger toothbrush "
    "tractor train treasure tree trumpet turtle umbrella unicorn vampire volcano watermelon whale windmill window wizard zebra"
).split()

REACTIONS = ("👍", "❤", "😂", "😮", "😢", "🎉", "🔥", "👀")
EMOJIS = (
    "😀 😁 😂 😅 😊 😉 😍 😘 😎 🤔 😐 🙄 😴 😢 😭 😡 "
    "😱 😇 🥳 🤯 🤖 👻 💀 👽 👍 👎 👏 🙌 🙏 💪 👋 👀 "
    "❤ 💔 🔥 ⭐ ✨ 🎉 🎁 🏆 🎮 🎵 🍕 🍔 ☕ 🚀 💻 🐍 "
    "✅ ❌ ❓ ❗ 💡 🔒 📎 📌 ⏰ ☀ 🌙 ⚡ 🐱 🐶 🌈 💯"
).split()

# Panic (eject) keys: setting name -> (Tk key names, pynput names)
# Keys for push to talk that Tk and pynput call by different names
TALK_KEYS = {"Control_L": "ctrl_l", "Control_R": "ctrl_r", "Shift_L": "shift_l", "Shift_R": "shift_r", "Alt_L": "alt_l", "Alt_R": "alt_gr",
             "ISO_Level3_Shift": "alt_gr", "space": "space", "Prior": "page_up", "Next": "page_down", "Print": "print_screen", "Return": "enter",
             "Super_L": "cmd", "Super_R": "cmd_r", "Win_L": "cmd", "Win_R": "cmd_r"}
EJECT_KEYS = {
    "alt": (("Alt_L", "Alt_R", "Meta_L", "Meta_R", "ISO_Level3_Shift", "Mode_switch"),
            ("alt", "alt_l", "alt_r", "alt_gr")),
    "ctrl": (("Control_L", "Control_R"), ("ctrl", "ctrl_l", "ctrl_r")),
    "f8": (("F8",), ("f8",)),
    "f9": (("F9",), ("f9",)),
    "f10": (("F10",), ("f10",)),
    "esc": (("Escape",), ("esc",)),
}


def _theme(name, bg, panel, field, fg, muted, accent, accent_fg, chat_bg, chat_fg, **extra):
    t = dict(name=name, bg=bg, panel=panel, field=field, fg=fg, muted=muted, accent=accent,
             accent_fg=accent_fg, chat_bg=chat_bg, chat_fg=chat_fg, join="#28A745", leave="#DC3545",
             alert="#D9660B", op="#8A2BE2", ver="#A67C00", afk="#28A745", info="#3A7BD5",
             private="#8A2BE2", hl_bg="#FFF176", hl_fg="#000000", ann_bg="#FF8C00", ann_fg="#FFFFFF",
             code_bg=field, names=None, mono=False)
    t.update(extra)
    return t


_LIGHT_NAMES = ("#1565C0", "#AD1457", "#00695C", "#C62828", "#4527A0", "#2E7D32", "#6D4C41", "#00838F")
_DARK_NAMES = ("#7CB7FF", "#FF8FB8", "#5FE0C6", "#FF9E80", "#B9A2FF", "#9BE37D", "#FFD166", "#6FDCF2")
_DARK_TAGS = dict(join="#57D98A", leave="#FF6B7A", alert="#FFB05C", op="#C79BFF", ver="#F2CC60",
                  afk="#57D98A", info="#7CB7FF", private="#D9A8FF", hl_bg="#5C5312", hl_fg="#FFFBE0",
                  names=_DARK_NAMES)


def _single_colour(c, **extra):
    d = {k: c for k in ("join", "leave", "alert", "op", "ver", "afk", "info", "private")}
    d.update(extra)
    return d


THEMES = {
    1: _theme("New Look", "#F3F5F9", "#E6EAF2", "#FFFFFF", "#1F2430", "#5F6777", "#306998", "#FFFFFF",
              "#FFFFFF", "#1F2430", code_bg="#EDF0F6", names=_LIGHT_NAMES),
    2: _theme("Classic", "#F0F0F0", "#E1E1E1", "#FFFFFF", "#000000", "#5A5A5A", "#C8C8C8", "#000000",
              "#FFFFFF", "#000000", **_single_colour("#000000", private="#8A2BE2", hl_bg="#FFFF00", code_bg="#EEEEEE")),
    3: _theme("Matrix", "#000000", "#061206", "#031003", "#00FF00", "#00A000", "#005A00", "#CCFFCC",
              "#000000", "#00FF00", **_single_colour("#00FF00", hl_bg="#004400", hl_fg="#CCFFCC",
                                                     ann_bg="#006600", mono=True)),
    4: _theme("Pink", "#FFE4EA", "#FFD0DA", "#FFF5F7", "#3A1020", "#8A4A5E", "#D6336C", "#FFFFFF",
              "#FFC0CB", "#000000", join="#1B6E33", leave="#A3112A", alert="#8A3B00", ver="#6B4E00",
              afk="#1B6E33", info="#1F4E99", op="#6A1BB1", private="#6A1BB1"),
    5: _theme("Mango", "#1A1A1A", "#242018", "#2A251C", "#FF8C1A", "#B87430", "#FF8C1A", "#1A1A1A",
              "#1A1A1A", "#FF8C1A", **_single_colour("#FF8C1A", op="#32CD32", hl_bg="#5C3A0A", hl_fg="#FFE0B8",
                                                     names=("#32CD32",))),
    6: _theme("Dark", "#1E2028", "#272A35", "#2F3340", "#E8EAF0", "#9AA1B2", "#4C8DFF", "#0B1220",
              "#16181F", "#E8EAF0", **_DARK_TAGS),
    7: _theme("Ocean", "#0B2233", "#10304A", "#163B5A", "#E3F4FF", "#8FB4CC", "#22C1C3", "#042028",
              "#081A28", "#E3F4FF", **_DARK_TAGS),
    8: _theme("Sunset", "#2B1830", "#3A2040", "#4A2950", "#FFEFE6", "#C9A3B8", "#FF7A59", "#2B0F14",
              "#201226", "#FFEFE6", **_DARK_TAGS),
}
SECRET_THEMES = (5,)


def _is_dark(colour):
    r, g, b = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
    return 0.299 * r + 0.587 * g + 0.114 * b < 128


def _mix(a, b, share):
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - share) + int(b[i:i + 2], 16) * share):02x}" for i in (1, 3, 5))


def custom_theme(c):
    """Turn the colours picked in the theme maker into a full theme."""
    extra = dict(_DARK_TAGS) if _is_dark(c["chat_bg"]) else {"names": _LIGHT_NAMES}
    return _theme("My theme", c["bg"], c["panel"], c["field"], c["fg"], _mix(c["fg"], c["bg"], 0.35), c["accent"],
                  "#FFFFFF" if _is_dark(c["accent"]) else "#101010", c["chat_bg"], c["chat_fg"], **extra)


def random_colours():
    """A random theme that is always readable."""
    hue = secrets.randbelow(360) / 360
    dark = secrets.randbelow(3) > 0
    shade = lambda light, sat=0.35, h=hue: "#" + "".join(f"{round(v * 255):02x}" for v in colorsys.hls_to_rgb(h % 1, light, sat))
    accent = shade(0.62 if dark else 0.38, 0.75, hue + 0.4)
    levels = (0.13, 0.19, 0.24, 0.93, 0.09, 0.93) if dark else (0.93, 0.87, 0.98, 0.12, 0.98, 0.12)
    keys = ("bg", "panel", "field", "fg", "chat_bg", "chat_fg")
    return dict({k: shade(v) for k, v in zip(keys, levels)}, accent=accent)

GENERAL_COMMANDS = """
  /help or /clist - Show this list
  /quit - Disconnect and leave the chat room
  /who - List all users currently online in the room
  /info <user> - Show a user's role, AFK state and status
  /realname - Display emails of 2FA verified users
  /ip - Display server IP and port details
  /ping - Measure the delay to the room
  /uptime - Show how long the room has been open
  /nick <name> - Change your username
  /afk - Toggle your Away From Keyboard status
  /status <text> - Set a custom status (/status clear to remove it)
  /msg <user> <msg> - Direct private message to a specific user
  /server <msg> - Direct private message to the host
  /reply <number | last> <text> - Reply to a message
  /edit <number | last> <text> - Edit your own message
  /delete <number | last> - Delete your own message
  /react <number | last> <emoji> - React to a message (again to undo)
  /me <action> - Describe what you are doing
  /poll <question> | <option> | <option> - Start a poll
  /vote <poll> <option number> - Vote in a poll (or click an option)
  /endpoll <poll> - Close your poll
  /share - Share one or more files with the room
  /sharefolder - Share a whole folder as a .zip
  /files - List all available shared files
  /download <id> - Download a shared file by ID
  /unshare <id> - Stop sharing a file
  /transfers - Show uploads and downloads (also in the menu, under Files)
  /popout - Put the chat in a small window that stays on top
  /board - Open the whiteboards: everyone's, and one of your own
  /live - Start a live, or join one that is on
  /call <user> - Call somebody, just the two of you
  /ttt <user> - Challenge someone to tic-tac-toe
  /game <chess | blackjack | pong | pool | snake | ttt | c4> [user] - Create a game anyone can join, or ask one user
  /voice - Record a voice message (up to 1 minute)
  /camera - Take a picture and send it
  /picture - Send a picture from a file
  /groups - Open your group chats. Play in there starts a game for that group only
  /system - Show or hide routine system messages
  /addons - Install extras such as encryption and the camera
  /perms - Show who is an operator and who can do what
  /mic - Choose and test your microphone
  /c4 <user> - Challenge someone to Connect Four
  /sketch [1-3] - Play draw and guess (/sketch stop to end it)
  /roll [2d20], /flip, /rps, /8ball <question> - Games of chance
  /remind <10s | 5m | 1h> <text> - Remind yourself later (only you see it)
  /search <text> - Find text in the chat (or press Ctrl+F)
  /schedule <10m | 1h> <text> - Send a message later
  /timer <5m> <label> - Start a timer everyone sees (/timer stop to end it)
  /todo - Open the shared to-do list (also /todo add, done or remove)
  /nudge <user> - Shake someone's window
  /color <colour | auto> - Pick the colour of your name
  /ignore <user> - Hide someone's messages (/unignore to undo)
  /dm <user> - Open a private chat window
  /screenshot - Take a screenshot and share it (you see it first)
  /theme - Make your own theme
  /save - Save the chat on your screen to a .txt file
  /settings - Open the settings window
  /clear or /clearchat - Clear chat screen buffer
  /ui <1|2|3|4|6|7|8|9> - Change UI theme (9 is your own)
  /pause - Freeze your chat screen (new messages are held back)
  /unpause - Resume your chat screen and load all held messages
  /eject_level <0|1|2|3> - Configure emergency eject level (0:Off, 1:Minimize, 2:Minimize&Leave, 3:Quit App)
  /show_ejection_level <0|1|2|3> - Set broadcast visibility filter for high-level ejections (0:Off, 1:All, 2:2&3, 3:Only 3)
  /opme <password> - Gain operator privileges using the OP password
"""

OPERATOR_COMMANDS = """
  /kick <user> - Kick a user from the room
  /ban <user/email> - Ban a user or email from the room
  /unban <query> - Unban a user, email, or IP address
  /banlist - Show all banned entries
  /mute <user> - Mute a user
  /unmute <user> - Unmute a user
  /warn <user> <reason> - Warn someone. They see the reason once, and only operators see the count
  /unwarn <user> [all] - Take away one warning, or all of them
  /whiteboard <on | off> - Turn everyone's whiteboard on or off
  /whiteboard <ban | unban> <user> - Choose whether somebody may use it
  /muteall - Mute all non-operator members
  /unmuteall - Unmute all muted members
  /mutelist - Show list of muted members
  /lock - Lock the room to prevent new connections
  /unlock - Unlock the room to allow new connections
  /password - Show current room password
  /config <key> <val> - Update server config
  /slowmode <seconds> - Limit how often members can post (0 to turn off)
  /filter <add|remove|list> <word> - Hide words in new messages
  /pin <number | last> - Pin a message to the top of the chat
  /unpin - Remove the pinned message
  /clear_board - Wipe the whiteboard
  /advance - Display advanced server statistics
  /announce <msg> - Send a server-wide announcement
  /op <user> - Grant operator privileges to a user
  /unop <user> - Revoke operator privileges from a user
  /op_password <pw|no> - Set or disable the /opme password
  /allow <feature> <everyone | operators | host> - Choose who can use a feature (host only)
  /permit <feature> <yes | no | auto> <user> - Choose it for one person (host only)
  /lives <normal | voice | off | end> - Lives and calls: with video, voice only, none at all, or end them all now (host only)
  /lives <optimise | video | shutdown> <number> - The same for one live or call. The Host Console shows the numbers (host only)
  /export - Export the loaded chat and a user/IP report to a .txt file
"""


# What the host can allow or forbid: name -> (who may do it at first, "...you to <this>", label)
RIGHTS = {
    "games": ("everyone", "start games", "Start games"),
    "pin": ("operators", "pin or unpin messages", "Pin and unpin messages"),
    "files": ("everyone", "share files", "Share files"),
    "pictures": ("everyone", "send pictures", "Send pictures"),
    "voice": ("everyone", "send voice messages", "Send voice messages"),
    "polls": ("everyone", "start polls", "Start polls"),
    "board": ("everyone", "draw on the whiteboard", "Draw on the whiteboard"),
    "todo": ("everyone", "change the to-do list", "Change the to-do list"),
    "timer": ("everyone", "start timers", "Start timers"),
    "nudge": ("everyone", "nudge people", "Nudge people"),
    "announce": ("operators", "make announcements", "Make announcements"),
    "live": ("operators", "start a live", "Start a live"),
    "calls": ("everyone", "call people", "Call in private and group chats"),
    "moderate": ("operators", "mute, kick, ban or delete others' messages", "Mute, kick, ban and delete"),
    "settings": ("operators", "change the room settings", "Change room settings"),
    "ops": ("operators", "make or remove operators", "Make operators"),
    "groups": ("everyone", "make group chats", "Make group chats"),
}
POWERS = ("moderate", "settings", "ops")         # only for the host and operators
LIVE_MODES = {"normal": "Normal, with video", "voice": "Optimise: voice only", "off": "No lives or calls at all"}
RIGHT_LEVELS = {"everyone": "Everyone", "operators": "Operators", "host": "Only the host"}
OWN_RIGHTS = {"auto": "Same as the room", "yes": "Allowed", "no": "Not allowed"}
LINE_RIGHTS = {"__share__": "files", "photo": "pictures", "voice": "voice", "draw": "board", "btext": "board"}
COMMAND_RIGHTS = {"/game": "games", "/ttt": "games", "/c4": "games", "/sketch": "games", "/pin": "pin", "/unpin": "pin", "/poll": "polls",
                  "/todo": "todo", "/timer": "timer", "/nudge": "nudge", "/announce": "announce", "/clear_board": "moderate"}
POWER_COMMANDS = [(start, right) for right, starts in (
    ("ops", ("/op ", "/unop ", "/op_password")),
    ("moderate", ("/mute", "/unmute", "/kick ", "/ban", "/unban", "/warn", "/unwarn", "/whiteboard")),
    ("settings", ("/lock", "/unlock", "/password", "/config", "/filter", "/slowmode", "/advance", "/export"))) for start in starts]


def _command_names(*texts):
    return sorted({c for t in texts for line in t.splitlines()
                   for c in re.findall(r"/[a-z0-9_]+", line.split(" - ")[0].split("<")[0])})


ALL_COMMANDS = _command_names(GENERAL_COMMANDS, OPERATOR_COMMANDS)
if "/unignore" not in ALL_COMMANDS:
    ALL_COMMANDS.append("/unignore")

# ======================================================================
#  ENCRYPTION LAYER (optional since V2.3.1)
#
#  The 'cryptography' module is OPTIONAL. Each room is either Encrypted or
#  not (chosen by the host, changeable with /config encryption on|off).
#  In an ENCRYPTED room every TCP connection (client <-> room server, and
#  peer <-> peer file transfers) is wrapped in a SecureSocket:
#
#   * Key exchange   : ephemeral X25519 (fresh keys per connection, so old
#                      traffic stays safe even if a key leaks later)
#   * Authentication : the server signs the handshake with a long-term
#                      Ed25519 identity key. Clients remember the key's
#                      fingerprint (like SSH known_hosts) and warn loudly
#                      if it ever changes.
#   * Encryption     : ChaCha20-Poly1305 on every frame. Frames carry a
#                      counter, so tampering, replay, reordering and
#                      dropped frames are all detected.
#
#  An encrypted room never falls back to plain text: joining it requires
#  the module, and a failed handshake just closes the connection.
#  Unencrypted rooms use ordinary sockets and are labelled as such in the
#  room list.
# ======================================================================
HANDSHAKE_TIMEOUT = 10
_MAGIC = b"LLK\x01"
_AUTH_CTX = b"LAN-Link server auth v1"
_KDF_INFO = b"LAN-Link v1 session keys"
_MAX_FRAME_PLAINTEXT = 32768
_TAG_LEN = 16


NO_FINGERPRINT = "0" * 64   # sent instead of a real fingerprint by clients on unencrypted connections


class HandshakeError(OSError):
    """The encrypted channel could not be established."""


class ServerKeyMismatch(HandshakeError):
    """The server's identity key differs from the one we expected."""
    def __init__(self, expected, got):
        super().__init__("The server's encryption identity does not match the one saved earlier")
        self.expected = expected
        self.got = got


def _config_dir():
    d = os.path.join(os.path.expanduser("~"), ".lan-link")
    try:
        os.makedirs(d, mode=0o700, exist_ok=True)
        return d
    except OSError:
        return None


def _public_raw(pub):
    return pub.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)


def fingerprint_of(pub_raw):
    return hashlib.sha256(pub_raw).hexdigest()


def format_fingerprint(fp):
    """Readable form of a fingerprint for people to compare (first 128 bits)."""
    short = (fp or "")[:32].upper()
    return " ".join(short[i:i + 4] for i in range(0, len(short), 4))


_identity_lock = threading.Lock()
_identity_cache = None


def load_or_create_identity():
    """This machine's long-term Ed25519 identity (kept in ~/.lan-link/)."""
    global _identity_cache
    with _identity_lock:
        if _identity_cache is not None:
            return _identity_cache
        d = _config_dir()
        path = os.path.join(d, "identity_ed25519.pem") if d else None
        key = None
        if path and os.path.exists(path):
            try:
                with open(path, "rb") as f:
                    loaded = serialization.load_pem_private_key(f.read(), password=None)
                if isinstance(loaded, Ed25519PrivateKey):
                    key = loaded
            except Exception:
                key = None
        if key is None:
            key = Ed25519PrivateKey.generate()
            if path:
                try:
                    pem = key.private_bytes(serialization.Encoding.PEM,
                                            serialization.PrivateFormat.PKCS8,
                                            serialization.NoEncryption())
                    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
                    with os.fdopen(fd, "wb") as f:
                        f.write(pem)
                except OSError:
                    pass  # still works for this session, just not remembered
        _identity_cache = key
        return key


class KnownHosts:
    """Remembers the identity fingerprint of every room server we've joined."""
    def __init__(self):
        d = _config_dir()
        self.path = os.path.join(d, "known_hosts.json") if d else None
        self.lock = threading.Lock()
        self.data = {}
        if self.path and os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, dict):
                    self.data = {str(k): str(v) for k, v in loaded.items()}
            except (OSError, ValueError):
                self.data = {}

    def get(self, host):
        with self.lock:
            return self.data.get(host)

    def set(self, host, fp):
        with self.lock:
            self.data[host] = fp
            if self.path:
                try:
                    with open(self.path, "w", encoding="utf-8") as f:
                        json.dump(self.data, f, indent=2)
                except OSError:
                    pass


KNOWN_HOSTS = KnownHosts() if HAS_CRYPTO else None


class _SecureReader(io.RawIOBase):
    """Lets SecureSocket.makefile() work like socket.makefile()."""
    def __init__(self, ssock):
        self._ssock = ssock

    def readable(self):
        return True

    def readinto(self, b):
        data = self._ssock.recv(len(b))
        b[:len(data)] = data
        return len(data)


class SecureSocket:
    """Drop-in stand-in for a connected socket that encrypts everything.

    Supports the calls this app uses: sendall, recv, makefile('r'),
    settimeout, close. sendall() is thread-safe. recv() never returns data
    from more than one frame, so each sendall() on one side lines up with
    a recv() on the other, just like the original handshake expected.
    """
    def __init__(self, raw, send_key, recv_key, peer_fp=None):
        self._raw = raw
        self._send_aead = ChaCha20Poly1305(send_key)
        self._recv_aead = ChaCha20Poly1305(recv_key)
        self._send_ctr = 0
        self._recv_ctr = 0
        self._send_lock = threading.Lock()
        self._rbuf = bytearray()   # raw bytes from the network
        self._pbuf = bytearray()   # decrypted bytes not yet read
        self._closed = False
        self.peer_fp = peer_fp

    @staticmethod
    def _nonce(counter):
        return b"\x00\x00\x00\x00" + counter.to_bytes(8, "big")

    def sendall(self, data):
        data = bytes(data)
        if not data:
            return
        with self._send_lock:
            if self._closed:
                raise OSError("Socket is closed")
            try:
                for i in range(0, len(data), _MAX_FRAME_PLAINTEXT):
                    chunk = data[i:i + _MAX_FRAME_PLAINTEXT]
                    header = struct.pack(">I", len(chunk) + _TAG_LEN)
                    ct = self._send_aead.encrypt(self._nonce(self._send_ctr), chunk, header)
                    self._send_ctr += 1
                    self._raw.sendall(header + ct)
            except OSError:
                # A half-written frame would corrupt the stream, so give up on it.
                self.close()
                raise

    def _fill(self):
        """Read and decrypt one frame into _pbuf. Returns False on a clean EOF."""
        while True:
            if len(self._rbuf) >= 4:
                (n,) = struct.unpack(">I", bytes(self._rbuf[:4]))
                if n < _TAG_LEN or n > _MAX_FRAME_PLAINTEXT + _TAG_LEN:
                    self.close()
                    raise OSError("Invalid encrypted frame received")
                if len(self._rbuf) >= 4 + n:
                    header = bytes(self._rbuf[:4])
                    ct = bytes(self._rbuf[4:4 + n])
                    del self._rbuf[:4 + n]
                    try:
                        pt = self._recv_aead.decrypt(self._nonce(self._recv_ctr), ct, header)
                    except InvalidTag:
                        self.close()
                        raise OSError("Message failed authentication - connection closed (possible tampering)")
                    self._recv_ctr += 1
                    self._pbuf.extend(pt)
                    return True
            chunk = self._raw.recv(65536)
            if not chunk:
                if self._rbuf:
                    raise OSError("Connection closed in the middle of a message")
                return False
            self._rbuf.extend(chunk)

    def recv(self, bufsize):
        if self._closed:
            return b""
        while not self._pbuf:
            if not self._fill():
                return b""
        out = bytes(self._pbuf[:bufsize])
        del self._pbuf[:bufsize]
        return out

    def makefile(self, mode="r", buffering=None, encoding="utf-8", errors="strict", newline=None):
        if "r" not in mode or "b" in mode:
            raise ValueError("SecureSocket.makefile only supports text read mode")
        return io.TextIOWrapper(io.BufferedReader(_SecureReader(self)),
                                encoding=encoding, errors=errors, newline=newline)

    def settimeout(self, value):
        self._raw.settimeout(value)

    def gettimeout(self):
        return self._raw.gettimeout()

    def shutdown(self, how):
        self._raw.shutdown(how)

    def fileno(self):
        return self._raw.fileno()

    def getpeername(self):
        return self._raw.getpeername()

    def getsockname(self):
        return self._raw.getsockname()

    def close(self):
        self._closed = True
        try:
            self._raw.close()
        except OSError:
            pass


def _recv_exact(raw, n):
    buf = bytearray()
    while len(buf) < n:
        chunk = raw.recv(n - len(buf))
        if not chunk:
            raise HandshakeError("Connection closed during the encryption handshake")
        buf.extend(chunk)
    return bytes(buf)


def _send_hs(raw, payload):
    raw.sendall(struct.pack(">H", len(payload)) + payload)


def _recv_hs(raw, max_len=256):
    (n,) = struct.unpack(">H", _recv_exact(raw, 2))
    if n > max_len:
        raise HandshakeError("Unexpected data during the encryption handshake "
                             "(the other side may be running an older, unencrypted version)")
    return _recv_exact(raw, n)


def _derive_keys(shared, transcript):
    okm = HKDF(algorithm=hashes.SHA256(), length=64, salt=transcript, info=_KDF_INFO).derive(shared)
    return okm[:32], okm[32:]   # client->server key, server->client key


def secure_client_handshake(raw, expected_fp=None):
    """Run the client side of the handshake over a connected socket.

    If expected_fp is given, the server must present exactly that identity
    or ServerKeyMismatch is raised BEFORE anything sensitive is sent.
    """
    eph = X25519PrivateKey.generate()
    client_hello = _MAGIC + _public_raw(eph.public_key()) + os.urandom(32)
    _send_hs(raw, client_hello)

    server_hello = _recv_hs(raw)
    if len(server_hello) != 4 + 32 + 32 + 32 + 64 or server_hello[:4] != _MAGIC:
        raise HandshakeError("The server did not respond with a valid encryption handshake")
    body, sig = server_hello[:-64], server_hello[-64:]
    srv_eph, ident_pub = body[4:36], body[68:100]
    transcript = hashlib.sha256(client_hello + body).digest()

    try:
        Ed25519PublicKey.from_public_bytes(ident_pub).verify(sig, _AUTH_CTX + transcript)
    except (InvalidSignature, ValueError):
        raise HandshakeError("The server failed to prove its identity")

    fp = fingerprint_of(ident_pub)
    if expected_fp and fp != expected_fp:
        raise ServerKeyMismatch(expected_fp, fp)

    try:
        shared = eph.exchange(X25519PublicKey.from_public_bytes(srv_eph))
    except ValueError:
        raise HandshakeError("Invalid key exchange")
    c2s, s2c = _derive_keys(shared, transcript)
    return SecureSocket(raw, send_key=c2s, recv_key=s2c, peer_fp=fp)


def secure_server_handshake(raw, identity):
    """Run the server side of the handshake using our long-term identity key."""
    client_hello = _recv_hs(raw)
    if len(client_hello) != 4 + 32 + 32 or client_hello[:4] != _MAGIC:
        raise HandshakeError("Client did not start an encryption handshake")

    eph = X25519PrivateKey.generate()
    body = _MAGIC + _public_raw(eph.public_key()) + os.urandom(32) + _public_raw(identity.public_key())
    transcript = hashlib.sha256(client_hello + body).digest()
    sig = identity.sign(_AUTH_CTX + transcript)
    _send_hs(raw, body + sig)

    try:
        shared = eph.exchange(X25519PublicKey.from_public_bytes(client_hello[4:36]))
    except ValueError:
        raise HandshakeError("Invalid key exchange")
    c2s, s2c = _derive_keys(shared, transcript)
    return SecureSocket(raw, send_key=s2c, recv_key=c2s)


class Chess:
    """The rules of chess. Squares are 0-63 from a8 to h1; white pieces are capitals."""
    START = "rnbqkbnrpppppppp" + "." * 32 + "PPPPPPPPRNBQKBNR"
    KNIGHT = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
    STRAIGHT = ((0, 1), (1, 0), (0, -1), (-1, 0))
    DIAGONAL = ((1, 1), (1, -1), (-1, 1), (-1, -1))

    def __init__(self, board=START, white=True, castle="KQkq", ep=None):
        self.board, self.white, self.castle, self.ep = list(board), white, castle, ep
        self.quiet_moves = 0        # half moves since a capture or pawn move
        self.seen = collections.Counter([self._key()])
        self.history = []           # moves in standard notation
        self.last = None

    def _key(self):
        return "".join(self.board), self.white, self.castle, self.ep

    def _mine(self, piece, white):
        return piece != "." and piece.isupper() == white

    def attacked(self, sq, by_white):
        r, c = divmod(sq, 8)
        b = self.board

        def at(rr, cc):
            return b[rr * 8 + cc] if 0 <= rr < 8 and 0 <= cc < 8 else "."

        def is_(piece, kinds):
            return self._mine(piece, by_white) and piece.lower() in kinds
        pawn_row = r + 1 if by_white else r - 1
        if any(is_(at(pawn_row, c + d), "p") for d in (-1, 1)):
            return True
        if any(is_(at(r + dr, c + dc), "n") for dr, dc in self.KNIGHT):
            return True
        for dirs, kinds in ((self.STRAIGHT, "rq"), (self.DIAGONAL, "bq")):
            for dr, dc in dirs:
                if is_(at(r + dr, c + dc), "k"):
                    return True
                rr, cc = r + dr, c + dc
                while 0 <= rr < 8 and 0 <= cc < 8:
                    if b[rr * 8 + cc] != ".":
                        if is_(b[rr * 8 + cc], kinds):
                            return True
                        break
                    rr, cc = rr + dr, cc + dc
        return False

    def in_check(self, white):
        return self.attacked(self.board.index("K" if white else "k"), not white)

    def _pseudo(self):
        b, w = self.board, self.white
        for sq, piece in enumerate(b):
            if not self._mine(piece, w):
                continue
            r, c = divmod(sq, 8)
            kind = piece.lower()
            if kind == "p":
                step = -1 if w else 1
                one = (r + step) * 8 + c
                targets = []
                if b[one] == ".":
                    targets.append(one)
                    if r == (6 if w else 1) and b[one + step * 8] == ".":
                        targets.append(one + step * 8)
                for d in (-1, 1):
                    if 0 <= c + d < 8 and (self._mine(b[one + d], not w) or one + d == self.ep):
                        targets.append(one + d)
                for t in targets:
                    for promo in ("qrbn" if t // 8 in (0, 7) else ("",)):
                        yield sq, t, promo
                continue
            if kind in "nk":
                for dr, dc in (self.KNIGHT if kind == "n" else self.STRAIGHT + self.DIAGONAL):
                    if 0 <= r + dr < 8 and 0 <= c + dc < 8 and not self._mine(b[(r + dr) * 8 + c + dc], w):
                        yield sq, (r + dr) * 8 + c + dc, ""
                if kind == "k":
                    row = 56 if w else 0
                    for flag, path, safe, to in (("K", (5, 6), (4, 5), 6), ("Q", (1, 2, 3), (4, 3), 2)):
                        if ((flag if w else flag.lower()) in self.castle and all(b[row + i] == "." for i in path)
                                and not any(self.attacked(row + i, not w) for i in safe)):
                            yield sq, row + to, ""
                continue
            for dr, dc in ({"r": self.STRAIGHT, "b": self.DIAGONAL}.get(kind) or self.STRAIGHT + self.DIAGONAL):
                rr, cc = r + dr, c + dc
                while 0 <= rr < 8 and 0 <= cc < 8 and not self._mine(b[rr * 8 + cc], w):
                    yield sq, rr * 8 + cc, ""
                    if b[rr * 8 + cc] != ".":
                        break
                    rr, cc = rr + dr, cc + dc

    def _apply(self, move):
        """Make a move on the board without checking it."""
        a, t, promo = move
        b, piece = self.board, self.board[a]
        capture = b[t] != "."
        b[t], b[a] = piece, "."
        if piece in "Pp":
            if t == self.ep:
                b[t + (8 if self.white else -8)] = "."
                capture = True
            if promo:
                b[t] = promo.upper() if self.white else promo
        if piece in "Kk" and abs(t - a) == 2:       # castling: the rook jumps over
            rook, to = (t + 1, t - 1) if t > a else (t - 2, t + 1)
            b[to], b[rook] = b[rook], "."
        self.ep = (a + t) // 2 if piece in "Pp" and abs(t - a) == 16 else None
        for corner, flag in ((63, "K"), (56, "Q"), (7, "k"), (0, "q")):
            if corner in (a, t):
                self.castle = self.castle.replace(flag, "")
        if a in (60, 4) and piece in "Kk":
            self.castle = "".join(f for f in self.castle if f.isupper() != self.white)
        self.white = not self.white
        return capture

    def legal(self):
        out = []
        saved = self.board[:], self.white, self.castle, self.ep
        for move in list(self._pseudo()):
            self._apply(move)
            if not self.in_check(saved[1]):
                out.append(move)
            self.board, self.white, self.castle, self.ep = saved[0][:], saved[1], saved[2], saved[3]
        return out

    @staticmethod
    def _name(sq):
        return "abcdefgh"[sq % 8] + str(8 - sq // 8)

    def play(self, move):
        """Play a legal move. Returns None, or how the game ended: 'win' or 'draw: reason'."""
        a, t, promo = move
        piece = self.board[a].upper()
        rivals = [m[0] for m in self.legal() if m[1] == t and m[0] != a and self.board[m[0]].upper() == piece]
        capture = self._apply(move)
        if piece == "K" and abs(t - a) == 2:
            text = "O-O" if t > a else "O-O-O"
        elif piece == "P":
            text = (self._name(a)[0] + "x" if capture else "") + self._name(t) + ("=" + promo.upper() if promo else "")
        else:
            name = self._name(a)
            which = ""
            if rivals:
                which = name[0] if all(q % 8 != a % 8 for q in rivals) else name[1] if all(q // 8 != a // 8 for q in rivals) else name
            text = piece + which + ("x" if capture else "") + self._name(t)
        self.quiet_moves = 0 if capture or piece == "P" else self.quiet_moves + 1
        self.last = (a, t)
        self.seen[self._key()] += 1
        check, stuck = self.in_check(self.white), not self.legal()
        self.history.append(text + ("#" if check and stuck else "+" if check else ""))
        if stuck:
            return "win" if check else "draw: stalemate"
        left = sorted(p.lower() for p in self.board if p not in ".Kk")
        if left in ([], ["b"], ["n"]):
            return "draw: not enough pieces"
        if self.seen[self._key()] >= 3:
            return "draw: the same position three times"
        if self.quiet_moves >= 100:
            return "draw: 50 moves without a capture or pawn move"
        return None


def hand_total(cards):
    """Best blackjack value of a hand. Aces count 11 while that fits."""
    total = sum({"A": 11, "K": 10, "Q": 10, "J": 10}.get(c[:-1]) or int(c[:-1]) for c in cards)
    aces = sum(c[0] == "A" for c in cards)
    while total > 21 and aces:
        total, aces = total - 10, aces - 1
    return total


# ======================================================================
#  VOICE MESSAGES
#  Recording uses what the computer already has: Windows' own sound system,
#  or 'arecord' on Linux. Sound is sent as 16 kHz IMA ADPCM (8 KB a second).
# ======================================================================
VOICE_RATE = 16000
VOICE_SECONDS = 60
DEFAULT_MIC = "Default microphone (chosen by the system)"
MAX_VOICE_BYTES = VOICE_RATE // 2 * (VOICE_SECONDS + 1)
_ADPCM_INDEX = (-1, -1, -1, -1, 2, 4, 6, 8) * 2
_ADPCM_STEP = []
for _i in range(89):
    _ADPCM_STEP.append(int(7 * 1.1 ** _i) if _i else 7)


def adpcm_encode(samples):
    step_table, index_table = _ADPCM_STEP, _ADPCM_INDEX
    guess = index = 0
    codes = bytearray()
    for s in samples:
        step = step_table[index]
        diff = s - guess
        code = 0
        if diff < 0:
            code, diff = 8, -diff
        change = step >> 3
        if diff >= step:
            code, diff, change = code | 4, diff - step, change + step
        if diff >= step >> 1:
            code, diff, change = code | 2, diff - (step >> 1), change + (step >> 1)
        if diff >= step >> 2:
            code, change = code | 1, change + (step >> 2)
        guess = min(32767, max(-32768, guess - change if code & 8 else guess + change))
        index = min(88, max(0, index + index_table[code]))
        codes.append(code)
    if len(codes) % 2:
        codes.append(0)
    return bytes(codes[i] | codes[i + 1] << 4 for i in range(0, len(codes), 2))


def adpcm_decode(data):
    step_table, index_table = _ADPCM_STEP, _ADPCM_INDEX
    guess = index = 0
    out = array.array("h")
    for byte in data:
        for code in (byte & 15, byte >> 4):
            step = step_table[index]
            change = step >> 3
            if code & 4:
                change += step
            if code & 2:
                change += step >> 1
            if code & 1:
                change += step >> 2
            guess = min(32767, max(-32768, guess - change if code & 8 else guess + change))
            index = min(88, max(0, index + index_table[code]))
            out.append(guess)
    return out


def write_wav(path, samples):
    samples = array.array("h", samples)
    if sys.byteorder == "big":
        samples.byteswap()
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(VOICE_RATE)
        w.writeframes(samples.tobytes())


def loudness_bars(samples, bars=28):
    size = max(1, len(samples) // bars)
    peaks = [max((abs(s) for s in samples[i * size:(i + 1) * size:8]), default=0) for i in range(bars)]
    top = max(max(peaks), 1)
    return "".join("▁▂▃▄▅▆▇█"[min(7, p * 8 // top)] for p in peaks)


def mono_16k(raw, channels, rate):
    """16-bit recorded sound as 16 kHz mono samples."""
    samples = array.array("h", raw[:len(raw) // (2 * channels) * 2 * channels])
    if sys.byteorder == "big":
        samples.byteswap()
    if channels > 1:
        # Some headsets only use one side, so take the louder channel.
        sides = [samples[c::channels] for c in range(channels)]
        samples = max(sides, key=lambda s: max((abs(v) for v in s[::7]), default=0))
    if rate != VOICE_RATE and samples:
        n = len(samples) * VOICE_RATE // rate
        last = len(samples) - 1
        out = array.array("h")
        for i in range(n):
            pos = i * rate / VOICE_RATE
            k = int(pos)
            a = samples[k]
            out.append(int(a + (samples[min(last, k + 1)] - a) * (pos - k)))
        samples = out
    return samples


def to_voice(raw, channels, rate):
    """A whole recording as 16 kHz mono samples, made louder if the microphone is quiet."""
    samples = mono_16k(raw, channels, rate)[:VOICE_RATE * VOICE_SECONDS]
    peak = max((abs(v) for v in samples), default=0)
    if SILENCE < peak < 12000:
        gain = min(12.0, 16000 / peak)
        samples = array.array("h", (int(v * gain) for v in samples))
    return samples


SILENCE = 12        # a working microphone always picks up more than this


class _WaveFormat(ctypes.Structure):
    _pack_ = 1
    _fields_ = [("tag", ctypes.c_ushort), ("channels", ctypes.c_ushort), ("rate", ctypes.c_uint32), ("bytes_sec", ctypes.c_uint32),
                ("align", ctypes.c_ushort), ("bits", ctypes.c_ushort), ("extra", ctypes.c_ushort)]


class _WaveHeader(ctypes.Structure):
    _fields_ = [("data", ctypes.c_void_p), ("size", ctypes.c_uint32), ("recorded", ctypes.c_uint32), ("user", ctypes.c_size_t),
                ("flags", ctypes.c_uint32), ("loops", ctypes.c_uint32), ("next", ctypes.c_void_p), ("reserved", ctypes.c_size_t)]


class _WaveInCaps(ctypes.Structure):
    _pack_ = 1
    _fields_ = [("maker", ctypes.c_ushort), ("product", ctypes.c_ushort), ("version", ctypes.c_uint32), ("name", ctypes.c_wchar * 32),
                ("formats", ctypes.c_uint32), ("channels", ctypes.c_ushort), ("reserved", ctypes.c_ushort)]


def _winmm():
    dll = ctypes.WinDLL("winmm")
    handle, header, size = ctypes.c_void_p, ctypes.POINTER(_WaveHeader), ctypes.c_uint32
    dll.waveInGetDevCapsW.argtypes = [ctypes.c_size_t, ctypes.POINTER(_WaveInCaps), size]
    dll.waveInOpen.argtypes = [ctypes.POINTER(handle), size, ctypes.POINTER(_WaveFormat), ctypes.c_size_t, ctypes.c_size_t, size]
    for name in ("waveInPrepareHeader", "waveInUnprepareHeader", "waveInAddBuffer"):
        getattr(dll, name).argtypes = [handle, header, size]
    for name in ("waveInStart", "waveInStop", "waveInReset", "waveInClose"):
        getattr(dll, name).argtypes = [handle]
    dll.waveInGetErrorTextW.argtypes = dll.waveOutGetErrorTextW.argtypes = [size, ctypes.c_wchar_p, size]
    dll.waveOutOpen.argtypes = dll.waveInOpen.argtypes
    for name in ("waveOutPrepareHeader", "waveOutUnprepareHeader", "waveOutWrite"):
        getattr(dll, name).argtypes = [handle, header, size]
    for name in ("waveOutReset", "waveOutClose"):
        getattr(dll, name).argtypes = [handle]
    return dll


def list_microphones():
    """[(name, device)] of every microphone this computer has, without the 'default' choice."""
    if os.name == "nt":
        dll, out = _winmm(), []
        for i in range(dll.waveInGetNumDevs()):
            caps = _WaveInCaps()
            if dll.waveInGetDevCapsW(i, ctypes.byref(caps), ctypes.sizeof(caps)) == 0:
                name, n = caps.name or f"Microphone {i + 1}", 2
                while name in [o[0] for o in out]:
                    name, n = f"{caps.name} ({n})", n + 1
                out.append((name, i))
        return out
    return linux_microphones()


# ----------------------------------------------------------------------
#  Sound on Linux: straight through the system's own sound library, which
#  nearly every desktop already has. The alsa-utils tools are the last choice.
# ----------------------------------------------------------------------
class _PulseSpec(ctypes.Structure):
    _fields_ = [("format", ctypes.c_int), ("rate", ctypes.c_uint32), ("channels", ctypes.c_uint8)]


class _PulseBuffer(ctypes.Structure):
    _fields_ = [(name, ctypes.c_uint32) for name in ("maxlength", "tlength", "prebuf", "minreq", "fragsize")]


_linux_libs = {}


def linux_library(name):
    """One of the system's sound libraries, or None. Looks again when it was missing, so an add-on works straight away."""
    if _linux_libs.get(name) is None:
        try:
            lib = ctypes.CDLL(name)
            p, i = ctypes.c_void_p, ctypes.c_int
            if name == PULSE:
                lib.pa_simple_new.argtypes = [ctypes.c_char_p, ctypes.c_char_p, i, ctypes.c_char_p, ctypes.c_char_p,
                                              ctypes.POINTER(_PulseSpec), p, ctypes.POINTER(_PulseBuffer), ctypes.POINTER(i)]
                lib.pa_simple_new.restype = p
                for f in (lib.pa_simple_read, lib.pa_simple_write):
                    f.argtypes = [p, p, ctypes.c_size_t, ctypes.POINTER(i)]
                lib.pa_simple_drain.argtypes = [p, ctypes.POINTER(i)]
                lib.pa_simple_free.argtypes = [p]
                lib.pa_simple_free.restype = None
            elif name == MPG123:
                lib.mpg123_new.argtypes, lib.mpg123_new.restype = [ctypes.c_char_p, p], p
                lib.mpg123_param.argtypes = [p, i, ctypes.c_long, ctypes.c_double]
                lib.mpg123_open.argtypes = [p, ctypes.c_char_p]
                lib.mpg123_getformat.argtypes = [p, p, p, p]
                lib.mpg123_read.argtypes = [p, p, ctypes.c_size_t, p]
                lib.mpg123_delete.argtypes, lib.mpg123_delete.restype = [p], None
            else:
                lib.snd_pcm_open.argtypes = [ctypes.POINTER(p), ctypes.c_char_p, i, i]
                lib.snd_pcm_set_params.argtypes = [p, i, i, ctypes.c_uint, ctypes.c_uint, i, ctypes.c_uint]
                for f in (lib.snd_pcm_readi, lib.snd_pcm_writei):
                    f.argtypes, f.restype = [p, p, ctypes.c_ulong], ctypes.c_long
                lib.snd_pcm_recover.argtypes = [p, i, i]
                lib.snd_pcm_drain.argtypes = lib.snd_pcm_close.argtypes = [p]
                lib.snd_strerror.argtypes, lib.snd_strerror.restype = [i], ctypes.c_char_p
        except (OSError, AttributeError):
            return None
        _linux_libs[name] = lib
    return _linux_libs[name]


PULSE, ALSA, MPG123 = "libpulse-simple.so.0", "libasound.so.2", "libmpg123.so.0"


def linux_sound_ready():
    return bool(linux_library(PULSE) or linux_library(ALSA) or shutil.which("arecord") and shutil.which("aplay"))


class LinuxSound:
    """16 kHz speech from a microphone (record) or to the speakers. device None means the system's default."""

    def __init__(self, record, device=None, rate=VOICE_RATE, channels=1):
        self.record, self.pulse, self.alsa, self.proc = record, None, None, None
        self.frame = 2 * channels
        second = rate * self.frame           # bytes
        problems = []
        if not (device or "").startswith("plughw:"):
            lib = linux_library(PULSE)
            if lib:
                error, none = ctypes.c_int(), 0xFFFFFFFF
                self.pulse = lib.pa_simple_new(None, b"LAN-Link", 2 if record else 1, device.encode() if device else None,
                                               b"Microphone" if record else b"Sound", ctypes.byref(_PulseSpec(3, rate, channels)), None,
                                               ctypes.byref(_PulseBuffer(none, second // 10, 0, none, second // 25)), ctypes.byref(error))
                if self.pulse:
                    return
                problems.append(f"the sound server said no (code {error.value})")
        lib = linux_library(ALSA)
        name = device if (device or "").startswith("plughw:") else "default"
        if lib:
            handle = ctypes.c_void_p()
            code = lib.snd_pcm_open(ctypes.byref(handle), name.encode(), 1 if record else 0, 0)
            if code >= 0:
                code = lib.snd_pcm_set_params(handle, 2, 3, channels, rate, 1, 120000)
                if code >= 0:
                    self.alsa = handle
                    return
                lib.snd_pcm_close(handle)
            problems.append(lib.snd_strerror(code).decode("utf-8", "replace"))
        tool = shutil.which("arecord" if record else "aplay")
        if not tool:
            raise OSError("; ".join(problems) or "this computer has no sound software. Get 'Microphone and speakers' on the Add-ons page")
        self.proc = subprocess.Popen([tool, "-q", "-t", "raw", "-f", "S16_LE", "-r", str(rate), "-c", str(channels), "--buffer-time=120000", "-D", name],
                                     stdin=subprocess.DEVNULL if record else subprocess.PIPE,
                                     stdout=subprocess.PIPE if record else subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if not record:
            try:
                import fcntl
                fcntl.fcntl(self.proc.stdin, 1031, 4096)        # a short pipe, so the sound is not late
            except (ImportError, OSError):
                pass

    def _alsa_all(self, data, call):
        """Read or write everything, and go on after a hiccup."""
        lib, done, frames = linux_library(ALSA), 0, len(data) // self.frame
        start = ctypes.addressof(data)
        for _ in range(200):
            n = call(self.alsa, start + done * self.frame, frames - done)
            if n < 0:
                if lib.snd_pcm_recover(self.alsa, n, 1) < 0:
                    raise OSError(lib.snd_strerror(n).decode("utf-8", "replace"))
                continue
            done += n
            if done >= frames:
                return
        raise OSError("the sound device does not respond")

    def read(self, size):
        if self.proc:
            raw = self.proc.stdout.read(size)
            if not raw:
                raise OSError("the microphone could not be opened")
            return raw
        data, error = ctypes.create_string_buffer(size), ctypes.c_int()
        if self.alsa:
            self._alsa_all(data, linux_library(ALSA).snd_pcm_readi)
        elif linux_library(PULSE).pa_simple_read(self.pulse, data, size, ctypes.byref(error)) < 0:
            raise OSError(f"the sound server stopped (code {error.value})")
        return data.raw

    def write(self, raw):
        """Waits until there is room, so this also keeps the pace."""
        if self.proc:
            self.proc.stdin.write(raw)
            self.proc.stdin.flush()
            return
        data, error = ctypes.create_string_buffer(raw, len(raw)), ctypes.c_int()
        if self.alsa:
            self._alsa_all(data, linux_library(ALSA).snd_pcm_writei)
        elif linux_library(PULSE).pa_simple_write(self.pulse, data, len(raw), ctypes.byref(error)) < 0:
            raise OSError(f"the sound server stopped (code {error.value})")

    def close(self, finish=False):
        """Call this from the thread that reads or writes. finish: first play what is still waiting."""
        if self.proc:
            if finish:
                self.proc.stdin.close()
                self.proc.wait(5)
            self.proc.kill()
            self.proc.wait()
        elif self.pulse:
            lib = linux_library(PULSE)
            if finish:
                lib.pa_simple_drain(self.pulse, None)
            lib.pa_simple_free(self.pulse)
        elif self.alsa:
            lib = linux_library(ALSA)
            if finish:
                lib.snd_pcm_drain(self.alsa)
            lib.snd_pcm_close(self.alsa)
        self.proc = self.pulse = self.alsa = None


def linux_microphones():
    """[(name, device)] from the sound server, or else straight from the sound cards."""
    try:
        text = subprocess.run(["pactl", "list", "sources"], capture_output=True, text=True, timeout=5, env=dict(os.environ, LC_ALL="C")).stdout
        found = [(d.strip(), n.strip()) for n, d in re.findall(r"^\s*Name: (.*)\n\s*Description: (.*)$", text, re.MULTILINE) if not n.endswith(".monitor")]
        if found:
            return found
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        with open("/proc/asound/cards", encoding="utf-8", errors="replace") as f:
            cards = dict(re.findall(r"^ *(\d+) \[.*?\]: .*? - (.*)$", f.read(), re.MULTILINE))
        with open("/proc/asound/pcm", encoding="utf-8", errors="replace") as f:
            return [(f"{cards.get(str(int(c)), 'Sound card ' + c)}, {name.strip()}", f"plughw:{int(c)},{int(d)}")
                    for c, d, name, rest in re.findall(r"^(\d+)-(\d+): (.*?) : (.*)$", f.read(), re.MULTILINE) if "capture" in rest]
    except OSError:
        return []


class Recorder:
    """Records from one microphone in the background. device None means the system's default."""
    PIECE, BUFFERS, POLL = 10, 8, 0.04         # pieces in a second, how many wait in line, how often to look

    def __init__(self, device=None):
        self.chunks, self.level, self.error = [], 0, ""
        self.rate, self.channels = VOICE_RATE, 1
        self.stopping = threading.Event()
        if os.name == "nt":
            self._open_windows(device)
            work = self._run_windows
        else:
            self.sound = LinuxSound(True, device)
            work = self._run_linux
        self.thread = threading.Thread(target=work, daemon=True)
        self.thread.start()

    def _add(self, raw):
        if raw:
            peaks = array.array("h", raw[:len(raw) // 2 * 2])[::4]
            self.level = max(max(peaks), -min(peaks))
            if sum(map(len, self.chunks)) < self.rate * self.channels * 2 * (VOICE_SECONDS + 1):
                self.chunks.append(raw)

    def _check(self, code):
        if code:
            text = ctypes.create_unicode_buffer(256)
            self.dll.waveInGetErrorTextW(code, text, 256)
            raise OSError(f"{text.value.strip() or 'Windows sound error'} (code {code})")

    def _open_windows(self, device):
        dll = self.dll = _winmm()
        if not dll.waveInGetNumDevs():
            raise OSError("Windows does not see any microphone")
        self.handle = ctypes.c_void_p()
        error = 0
        # Ask for the best format first, then for what nearly every sound card can do.
        # Flag 4 lets Windows convert the sound for a microphone that was picked by name.
        for rate, channels in ((VOICE_RATE, 1), (44100, 1), (48000, 1), (48000, 2), (44100, 2)):
            fmt = _WaveFormat(1, channels, rate, rate * channels * 2, channels * 2, 16, 0)
            for flags in ((0,) if device is None else (0, 4)):
                error = dll.waveInOpen(ctypes.byref(self.handle), 0xFFFFFFFF if device is None else device, ctypes.byref(fmt), 0, 0, flags)
                if not error:
                    break
            if not error:
                self.rate, self.channels = rate, channels
                break
        self._check(error)
        size = self.rate // self.PIECE * self.channels * 2
        self.buffers = []
        try:
            for _ in range(self.BUFFERS):
                data = ctypes.create_string_buffer(size)
                head = _WaveHeader(data=ctypes.addressof(data), size=size)
                self._check(dll.waveInPrepareHeader(self.handle, ctypes.byref(head), ctypes.sizeof(head)))
                self.buffers.append((head, data))
                self._check(dll.waveInAddBuffer(self.handle, ctypes.byref(head), ctypes.sizeof(head)))
            self._check(dll.waveInStart(self.handle))
        except OSError:
            self._close_windows()
            raise

    def _collect(self, again):
        """Take the full buffers in order and, while recording, hand them back to Windows."""
        while self.buffers and self.buffers[0][0].flags & 1:
            head, data = self.buffers.pop(0)
            self._add(data.raw[:head.recorded])
            if again:
                self.buffers.append((head, data))
                head.recorded = 0
                head.flags &= ~1
                self._check(self.dll.waveInAddBuffer(self.handle, ctypes.byref(head), ctypes.sizeof(head)))
            else:
                self.dll.waveInUnprepareHeader(self.handle, ctypes.byref(head), ctypes.sizeof(head))

    def _close_windows(self):
        self.dll.waveInStop(self.handle)
        self.dll.waveInReset(self.handle)      # hands back the half-full buffers
        self._collect(False)
        for head, _ in self.buffers:
            self.dll.waveInUnprepareHeader(self.handle, ctypes.byref(head), ctypes.sizeof(head))
        self.dll.waveInClose(self.handle)

    def _run_windows(self):
        try:
            while not self.stopping.wait(self.POLL):
                self._collect(True)
        except OSError as e:       # for example: the microphone was unplugged
            self.error = str(e)
        self._close_windows()

    def _run_linux(self):
        try:
            while not self.stopping.is_set():
                self._add(self.sound.read(VOICE_RATE * 2 // self.PIECE))
        except OSError as e:
            self.error = str(e)
        self.sound.close()

    def stop(self):
        """Stop and return the sound as 16 kHz samples. Can take a moment, so call it from a thread."""
        self.stopping.set()
        self.thread.join(3)
        return to_voice(b"".join(self.chunks), self.channels, self.rate)

    def cancel(self):
        self.stopping.set()


def mp3_ready():
    """Whether this Linux computer can read MP3s."""
    return bool(linux_library(MPG123) or shutil.which("mpg123") or shutil.which("ffmpeg"))


def read_mp3(path):
    """The sound of an MP3 in pieces, as 44100 Hz stereo with 16 bits. Only used on Linux."""
    lib = linux_library(MPG123)
    if not lib:
        tool = shutil.which("mpg123")
        command = [tool, "-q", "-s", "-r", "44100", "--stereo", path] if tool else \
            [shutil.which("ffmpeg"), "-v", "quiet", "-i", path, "-f", "s16le", "-ar", "44100", "-ac", "2", "-"]
        proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        try:
            for piece in iter(lambda: proc.stdout.read(8820), b""):
                yield piece
        finally:
            proc.kill()
            proc.wait()
        return
    lib.mpg123_init()
    handle = lib.mpg123_new(None, None)
    try:
        lib.mpg123_param(handle, 2, 0x20 | 0x8, 0.0)         # quiet, and always stereo
        lib.mpg123_param(handle, 3, 44100, 0.0)              # always the same speed
        rate, channels, kind = ctypes.c_long(), ctypes.c_int(), ctypes.c_int()
        if lib.mpg123_open(handle, os.fsencode(path)) or lib.mpg123_getformat(handle, ctypes.byref(rate), ctypes.byref(channels), ctypes.byref(kind)):
            raise OSError("this file is not an MP3 that can be read")
        data, done = ctypes.create_string_buffer(8820), ctypes.c_size_t()
        while True:
            code = lib.mpg123_read(handle, data, len(data), ctypes.byref(done))
            if done.value:
                yield data.raw[:done.value]
            if code not in (0, -11):          # -11 is only a notice that the format is known now
                return
    finally:
        lib.mpg123_delete(handle)


class Player:
    """Plays one sound at a time in the background: a .wav file or an MP3."""
    proc = stopped = song = None
    used = False        # stopping can be slow on Windows, so it is skipped when nothing was played

    @classmethod
    def play(cls, path):
        cls.stop()
        cls.used = True
        if os.name == "nt":
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
            return
        if sys.platform == "darwin":
            cls.proc = subprocess.Popen(["afplay", path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        with wave.open(path) as f:
            raw = f.readframes(f.getnframes())
        sound, stopped = LinuxSound(False), threading.Event()

        def work():
            try:
                for i in range(0, len(raw), VOICE_RATE // 5):
                    if stopped.is_set():
                        break
                    sound.write(raw[i:i + VOICE_RATE // 5])
                sound.close(finish=not stopped.is_set())
            except (OSError, subprocess.SubprocessError):
                sound.close()
        cls.stopped = stopped
        threading.Thread(target=work, daemon=True).start()

    @staticmethod
    def _mci(command):
        """Windows' own media player. Every command has to come from the same thread, which is the window's."""
        out = ctypes.create_unicode_buffer(256)
        code = ctypes.windll.winmm.mciSendStringW(ctypes.c_wchar_p(command), out, 255, None)
        if code:
            ctypes.windll.winmm.mciGetErrorStringW(code, out, 255)
            raise OSError(out.value.strip() or f"Windows sound error {code}")
        return out.value

    @classmethod
    def play_mp3(cls, path):
        cls.stop()
        if os.name == "nt":
            cls._mci(f'open "{path}" type mpegvideo alias lanlink')
            cls.used = cls.song = True
            cls._mci("play lanlink")
            return
        if sys.platform == "darwin":
            cls.play(path)
            cls.song = True
            return
        if not mp3_ready():
            raise OSError("this needs a small add-on. Type /addons and install 'Play MP3s'")
        pieces = read_mp3(path)
        first = next(pieces, None)         # a broken file shows its problem here
        if not first:
            raise OSError("there is no sound in this file")
        sound, stopped = LinuxSound(False, rate=44100, channels=2), threading.Event()

        def work():
            try:
                sound.write(first)
                for piece in pieces:
                    if stopped.is_set():
                        break
                    sound.write(piece)
                sound.close(finish=not stopped.is_set())
            except (OSError, subprocess.SubprocessError):
                sound.close()
            finally:
                stopped.set()
                pieces.close()
        cls.stopped, cls.used, cls.song = stopped, True, True
        threading.Thread(target=work, daemon=True).start()

    @classmethod
    def song_on(cls):
        """Whether an MP3 is still playing."""
        if not cls.song:
            return False
        if os.name == "nt":
            try:
                return cls._mci("status lanlink mode") == "playing"
            except OSError:
                return False
        return not cls.stopped.is_set() if cls.stopped else bool(cls.proc and cls.proc.poll() is None)

    @classmethod
    def stop(cls):
        if not cls.used:
            return
        cls.used = False
        song, cls.song = cls.song, None
        if os.name == "nt" and song:
            try:
                cls._mci("close lanlink")
            except OSError:
                pass
        elif os.name == "nt":
            import winsound
            winsound.PlaySound(None, 0)
        elif cls.stopped:
            cls.stopped.set()
        elif cls.proc and cls.proc.poll() is None:
            cls.proc.kill()
            cls.proc.wait(3)


# ----------------------------------------------------------------------
#  Live sound: small pieces of 16 kHz speech, one byte per sample (mu-law)
# ----------------------------------------------------------------------
LIVE_PIECE = VOICE_RATE // 25          # samples in one piece: a 25th of a second


def _ulaw_tables():
    """Two tables: sample -> byte for speaking, and byte -> sample for listening."""
    back = array.array("h")
    for b in range(256):
        c = ~b & 0xFF
        v = (((c & 15) << 3) + 132 << (c >> 4 & 7)) - 132
        back.append(-v if c & 128 else v)
    out = bytearray(65536)
    for n in range(-32768, 32768, 4):          # speech doesn't need the last two bits
        v = min(32635, abs(n)) + 132
        part = v.bit_length() - 8
        out[n & 0xFFFF:(n & 0xFFFF) + 4] = bytes([~((128 if n < 0 else 0) | part << 4 | v >> part + 3 & 15) & 0xFF]) * 4
    return bytes(out), back


ULAW, ULAW_BACK = _ulaw_tables()


def ulaw_encode(samples):
    return bytes([ULAW[v & 0xFFFF] for v in samples])


def ulaw_decode(data):
    return array.array("h", [ULAW_BACK[b] for b in data])


def _fft(x):
    n = len(x)
    if n == 4:
        a, b, c, d = x
        p, q, r, s = a + c, a - c, b + d, (b - d) * -1j
        return [p + r, q + s, p - r, q - s]
    even, odd = _fft(x[::2]), list(map(operator.mul, _FFT_TURN[n], _fft(x[1::2])))
    return list(map(operator.add, even, odd)) + list(map(operator.sub, even, odd))


_FFT_TURN = {n: [complex(math.cos(2 * math.pi * k / n), -math.sin(2 * math.pi * k / n)) for k in range(n // 2)] for n in (8, 16, 32, 64, 128, 256, 512)}


class NoiseFilter:
    """Takes rumble, hum and steady noise out of speech while it comes in.

    It learns how loud each pitch is when nobody speaks and turns down the pitches that don't rise above that.
    """
    SIZE, HALF = 512, 256
    WINDOW = [math.sin(math.pi * (i + 0.5) / 512) for i in range(512)]
    LEAST = 0.1                     # what is left of the noise. Complete silence sounds like a broken line

    def __init__(self):
        self.waiting = [0.0] * self.HALF        # samples that still need the next ones
        self.tail = [0.0] * self.HALF
        n = self.HALF + 1
        self.power, self.noise, self.gain = None, None, [1.0] * n
        # Below 80 Hz there is no voice, only rumble and hum
        self.low = [0.0, 0.0, 0.3, 0.8, 1.0] + [1.0] * (n - 5)

    def _gains(self, spectrum):
        now = [v.real * v.real + v.imag * v.imag + 1.0 for v in spectrum]
        if self.power is None:
            self.power, self.noise = now, now[:]
        self.power = power = [0.75 * p + 0.25 * v for p, v in zip(self.power, now)]
        self.noise = noise = [p if p < m else m * 1.004 for p, m in zip(power, self.noise)]
        # The quietest moment is lower than the average noise, so count it almost twice. More makes voices hollow
        want = [max(self.LEAST, 1.0 - 1.8 * m / p) for m, p in zip(noise, power)]
        want = [want[0]] + [(a + 2 * b + c) / 4 for a, b, c in zip(want, want[1:], want[2:])] + [want[-1]]
        self.gain = [w if w > g else 0.6 * g + 0.4 * w for w, g in zip(want, self.gain)]
        return [g * k for g, k in zip(self.gain, self.low)]

    def clean(self, samples):
        """The same sound without the noise, about a 30th of a second later. The number of samples varies a little."""
        self.waiting += samples
        out, half, size, window = [], self.HALF, self.SIZE, self.WINDOW
        while len(self.waiting) >= 3 * half:
            # Two frames at once: one as the real half and one as the imaginary half
            one = map(operator.mul, self.waiting, window)
            two = map(operator.mul, self.waiting[half:3 * half], window)
            f = _fft(list(map(complex, one, two)))
            back = [f[0]] + f[:0:-1]
            a = [(x + y.conjugate()) / 2 for x, y in zip(f[:half + 1], back)]
            b = [(x - y.conjugate()) / 2j for x, y in zip(f[:half + 1], back)]
            a = list(map(operator.mul, a, self._gains(a)))
            b = list(map(operator.mul, b, self._gains(b)))
            whole = [x + 1j * y for x, y in zip(a, b)] + [x.conjugate() + 1j * y.conjugate() for x, y in zip(a[half - 1:0:-1], b[half - 1:0:-1])]
            t = _fft([v.conjugate() for v in whole])            # and back to sound
            one = [v.real / size * w for v, w in zip(t, window)]
            two = [-v.imag / size * w for v, w in zip(t, window)]
            out += map(operator.add, self.tail, one[:half])
            out += map(operator.add, one[half:], two[:half])
            self.tail = two[half:]
            del self.waiting[:2 * half]
        return out


class LiveMic(Recorder):
    """The microphone during a live. Calls send(data) for each piece."""
    PIECE, BUFFERS, POLL = 25, 16, 0.015

    def __init__(self, device, send, no_hum=True):
        self.filter = NoiseFilter() if no_hum else None
        self.send, self.gain, self.loud, self.noise = send, 1.0, 0, 40.0
        self.heard, self.output = 0.0, 0
        super().__init__(device)

    def _add(self, raw):
        samples = mono_16k(raw, self.channels, self.rate)
        if not samples or self.stopping.is_set():
            return
        peak = self.level = self.output = max(max(samples), -min(samples))
        hum = self.filter               # the window may switch it on or off at any moment
        if hum:
            samples = hum.clean(samples)
            if not samples:
                return
            peak = self.output = max(max(samples), -min(samples))
        # What the room sounds like when nobody speaks. Falls at once, rises slowly
        self.noise = max(8.0, peak if peak < self.noise else self.noise * 1.006)
        if peak > max(SILENCE * 2, self.noise * 1.7):          # somebody speaks
            self.heard = time.time()
            # A quiet microphone is made louder, slowly, so the sound doesn't pump
            self.loud = max(peak, self.loud * 0.99)
            want = min(12.0, max(1.0, 14000 / max(1, self.loud)))
            self.gain = want if want < self.gain else self.gain + (want - self.gain) * 0.08
        # Everything is sent, also between words. Guessing what is speech could cut somebody off
        self.send(ulaw_encode([max(-32000, min(32000, int(v * self.gain))) for v in samples]))


class LiveSpeaker:
    """Plays everybody who speaks in a live, mixed together, as soon as it arrives."""
    START, MOST = VOICE_RATE // 11, VOICE_RATE // 2         # wait for this much first; never lag more than this

    def __init__(self):
        self.lock = threading.Lock()
        self.voices = {}            # uid -> [samples waiting, playing already?]
        self.error = ""
        self.stopping = threading.Event()
        if os.name == "nt":
            self._open_windows()
            work = self._run_windows
        else:
            self.sound = LinuxSound(False)
            work = self._run_linux
        self.thread = threading.Thread(target=work, daemon=True)
        self.thread.start()

    def feed(self, uid, samples):
        with self.lock:
            v = self.voices.setdefault(uid, [array.array("h"), False])
            v[0].extend(samples)
            if len(v[0]) > self.MOST:           # the network was slow: skip to now
                del v[0][:-self.START]

    def mix(self, n):
        """The next n samples of everybody together."""
        parts = []
        with self.lock:
            for v in self.voices.values():
                if len(v[0]) >= self.START:
                    v[1] = True
                if v[1]:
                    parts.append(v[0][:n])
                    del v[0][:n]
                    v[1] = bool(v[0])
                elif v[0]:
                    v.append(0)                 # a short leftover is played after a few rounds
                    if len(v) > 6:
                        v[1] = True
                if v[1]:
                    del v[2:]
        out = array.array("h", bytes(2 * n))
        if len(parts) == 1:
            out[:len(parts[0])] = parts[0]
        else:
            for i in range(n) if parts else ():
                out[i] = max(-32768, min(32767, sum(p[i] for p in parts if i < len(p))))
        return out

    def _open_windows(self):
        dll = self.dll = _winmm()
        self.handle = ctypes.c_void_p()
        fmt = _WaveFormat(1, 1, VOICE_RATE, VOICE_RATE * 2, 2, 16, 0)
        error = dll.waveOutOpen(ctypes.byref(self.handle), 0xFFFFFFFF, ctypes.byref(fmt), 0, 0, 0)
        if error:
            text = ctypes.create_unicode_buffer(256)
            dll.waveOutGetErrorTextW(error, text, 256)
            raise OSError(f"{text.value.strip() or 'Windows sound error'} (code {error})")

    def _run_windows(self):
        dll, buffers, size = self.dll, [], VOICE_RATE // 40         # five buffers of a 40th of a second
        head_size = ctypes.sizeof(_WaveHeader)
        for _ in range(5):
            data = ctypes.create_string_buffer(size * 2)
            head = _WaveHeader(data=ctypes.addressof(data), size=size * 2)
            dll.waveOutPrepareHeader(self.handle, ctypes.byref(head), head_size)
            head.flags |= 1             # free
            buffers.append((head, data))
        while not self.stopping.is_set():
            while buffers[0][0].flags & 1:
                head, data = buffers.pop(0)
                sound = self.mix(size).tobytes()
                ctypes.memmove(data, sound, len(sound))
                head.flags &= ~1
                code = dll.waveOutWrite(self.handle, ctypes.byref(head), head_size)
                buffers.append((head, data))
                if code:
                    self.error = f"the sound stopped (code {code})"
                    self.stopping.set()
                    break
            self.stopping.wait(0.008)
        dll.waveOutReset(self.handle)
        for head, _ in buffers:
            dll.waveOutUnprepareHeader(self.handle, ctypes.byref(head), head_size)
        dll.waveOutClose(self.handle)

    def _run_linux(self):
        try:
            while not self.stopping.is_set():
                self.sound.write(self.mix(LIVE_PIECE).tobytes())
        except (OSError, ValueError) as e:
            if not self.stopping.is_set():
                self.error = str(e)
        self.sound.close()

    def stop(self):
        self.stopping.set()


# ======================================================================
#  PICTURES AND CAMERA
#  Pictures are always re-made as a fresh JPEG before sending, so hidden
#  details such as the place a photo was taken never leave this computer.
#  Reading JPEG uses Pillow or OpenCV if installed, otherwise Windows itself.
# ======================================================================
MAX_PHOTO_BYTES = 480_000


def jpeg_size(data):
    """(width, height) of a JPEG, read from its header without opening it. None if it isn't one."""
    if data[:3] != b"\xff\xd8\xff":
        return None
    i = 2
    while i + 9 < len(data) and data[i] == 0xFF:
        kind = data[i + 1]
        if kind == 0xFF:
            i += 1
            continue
        if 0xC0 <= kind <= 0xCF and kind not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return (w, h) if w and h else None
        i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    return None


def photo_way_up(data):
    """Which way a phone was held for a JPEG: the Exif number 1 to 8, where 1 is upright."""
    at = 2
    while data[:2] == b"\xff\xd8" and at + 4 <= len(data) and data[at] == 0xFF and data[at + 1] not in (0xD9, 0xDA):
        length = int.from_bytes(data[at + 2:at + 4], "big")
        part = data[at + 4:at + 2 + length]
        if data[at + 1] == 0xE1 and part[:6] == b"Exif\0\0":
            tiff = part[6:]
            order = "little" if tiff[:2] == b"II" else "big"
            table = int.from_bytes(tiff[4:8], order)
            for i in range(int.from_bytes(tiff[table:table + 2], order)):
                entry = tiff[table + 2 + i * 12:table + 14 + i * 12]
                if len(entry) == 12 and int.from_bytes(entry[:2], order) == 0x112:
                    way = int.from_bytes(entry[8:10], order)
                    return way if 1 <= way <= 8 else 1
            return 1
        at += 2 + max(2, length)
    return 1


def _convert_gdiplus(data, max_w, max_h, kind):
    """Windows' own picture reader, for computers without Pillow and OpenCV."""
    gdi = ctypes.WinDLL("gdiplus")
    ptr, real, num = ctypes.c_void_p, ctypes.c_float, ctypes.c_int

    class Startup(ctypes.Structure):
        _fields_ = [("version", ctypes.c_uint32), ("callback", ptr), ("no_thread", num), ("no_codecs", num)]

    for name, args in (("GdipCreateBitmapFromStream", [ptr, ptr]), ("GdipGetImageWidth", [ptr, ptr]), ("GdipGetImageHeight", [ptr, ptr]),
                       ("GdipImageRotateFlip", [ptr, num]), ("GdipCreateBitmapFromScan0", [num, num, num, num, ptr, ptr]),
                       ("GdipGetImageGraphicsContext", [ptr, ptr]), ("GdipGraphicsClear", [ptr, ctypes.c_uint32]),
                       ("GdipSetInterpolationMode", [ptr, num]), ("GdipDrawImageRect", [ptr, ptr, real, real, real, real]),
                       ("GdipSaveImageToFile", [ptr, ctypes.c_wchar_p, ptr, ptr]), ("GdipDeleteGraphics", [ptr]),
                       ("GdipDisposeImage", [ptr]), ("GdiplusShutdown", [ctypes.c_size_t])):
        getattr(gdi, name).argtypes = args

    def check(code):
        if code:
            raise OSError(f"Windows could not read the picture (code {code})")

    shlwapi = ctypes.WinDLL("shlwapi")
    shlwapi.SHCreateMemStream.restype = ptr
    shlwapi.SHCreateMemStream.argtypes = [ctypes.c_char_p, ctypes.c_uint32]
    token = ctypes.c_size_t()
    check(gdi.GdiplusStartup(ctypes.byref(token), ctypes.byref(Startup(1, None, 0, 0)), None))
    stream = shlwapi.SHCreateMemStream(data, len(data))
    image, copy, canvas = ptr(), ptr(), ptr()
    fd, path = tempfile.mkstemp(suffix="." + kind)
    os.close(fd)
    try:
        check(gdi.GdipCreateBitmapFromStream(stream, ctypes.byref(image)))
        for turn in {2: (4,), 3: (2,), 4: (6,), 5: (1, 4), 6: (1,), 7: (3, 4), 8: (3,)}.get(photo_way_up(data), ()):
            gdi.GdipImageRotateFlip(image, turn)        # 1, 2, 3 are quarter turns, 4 is a mirror
        w, h = ctypes.c_uint32(), ctypes.c_uint32()
        check(gdi.GdipGetImageWidth(image, ctypes.byref(w)))
        check(gdi.GdipGetImageHeight(image, ctypes.byref(h)))
        share = min(1, max_w / w.value, max_h / h.value)
        nw, nh = max(1, int(w.value * share)), max(1, int(h.value * share))
        check(gdi.GdipCreateBitmapFromScan0(nw, nh, 0, 0x21808, None, ctypes.byref(copy)))      # 24 bits per pixel
        check(gdi.GdipGetImageGraphicsContext(copy, ctypes.byref(canvas)))
        gdi.GdipGraphicsClear(canvas, 0xFFFFFFFF)
        gdi.GdipSetInterpolationMode(canvas, 7)
        check(gdi.GdipDrawImageRect(canvas, image, 0, 0, nw, nh))
        encoder = uuid.UUID("{557CF40%s-1A04-11D3-9A73-0000F81EF32E}" % ("6" if kind == "png" else "1")).bytes_le
        check(gdi.GdipSaveImageToFile(copy, path, encoder, None))
        with open(path, "rb") as f:
            return f.read()
    finally:
        if canvas:
            gdi.GdipDeleteGraphics(canvas)
        for im in (copy, image):
            if im:
                gdi.GdipDisposeImage(im)
        if stream:
            release = ctypes.WINFUNCTYPE(ctypes.c_ulong)(2, "Release")      # the stream itself is the hidden first argument
            release(ptr(stream))
        gdi.GdiplusShutdown(token)
        try:
            os.remove(path)
        except OSError:
            pass


def convert_picture(data, max_w, max_h, kind="png"):
    """Shrink a picture (the bytes of a file) to fit, as new 'png' or 'jpeg' bytes. Raises OSError if it can't."""
    try:
        from PIL import Image, ImageOps
        have_pillow = True
    except ImportError:
        have_pillow = False
    try:
        if have_pillow:
            with Image.open(io.BytesIO(data)) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode in ("RGBA", "LA", "P"):
                    im = im.convert("RGBA")
                    white = Image.new("RGBA", im.size, "white")
                    im = Image.alpha_composite(white, im)
                im = im.convert("RGB")
                im.thumbnail((max_w, max_h))
                out = io.BytesIO()
                im.info.clear()
                im.save(out, "PNG" if kind == "png" else "JPEG", **({} if kind == "png" else {"quality": 85}))
                return out.getvalue()
        if os.name == "nt":
            return _convert_gdiplus(data, max_w, max_h, kind)
        cv2 = load_camera_module()
        if cv2:
            import numpy
            frame = cv2.imdecode(numpy.frombuffer(data, numpy.uint8), cv2.IMREAD_COLOR)
            if frame is not None:
                return frame_to_file(cv2, frame, max_w, max_h, kind)
            raise OSError("this file is not a picture that can be read")
    except Exception:
        raise OSError("this file is not a picture that can be read")
    raise OSError("showing this needs an add-on. Type /addons to install 'Pictures and screenshots'")


def make_photo(data):
    """A picture file turned into a JPEG small enough to send."""
    for side in (1600, 1280, 1000, 800, 600, 400):
        out = convert_picture(data, side, side, "jpeg")
        if len(out) <= MAX_PHOTO_BYTES:
            return out
    raise OSError("the picture is too detailed to send")


_camera_module = None
ADDON_ERRORS = {}           # add-on -> why it could not be loaded although it is there


def load_camera_module():
    """OpenCV, or None when it isn't installed. It is only loaded when it's needed, because that takes a second."""
    if _camera_module is None and not _try_camera_module() and "camera" in ADDON_ERRORS:
        find_new_modules()              # perhaps the working copy in this person's own folder was not looked at
        _try_camera_module()
    return _camera_module


def _try_camera_module():
    global _camera_module
    if _camera_module is None:
        try:
            import cv2
            cv2.VideoCapture, cv2.imdecode              # an empty leftover folder can also be imported
            _camera_module = cv2
            ADDON_ERRORS.pop("camera", None)
        except ModuleNotFoundError as e:
            if e.name != "cv2":                         # it is there, but something it needs isn't
                ADDON_ERRORS["camera"] = str(e)
            _forget_module("cv2")
            return None
        except Exception as e:
            ADDON_ERRORS["camera"] = " ".join(str(e).split())[:300] or type(e).__name__
            _forget_module("cv2")
            return None
    return _camera_module


def _forget_module(name):
    """After a failed import, so that the next try really starts again. OpenCV also leaves a mark that stops every later try."""
    for m in [m for m in sys.modules if m == name or m.startswith(name + ".")]:
        del sys.modules[m]
    if name == "cv2" and hasattr(sys, "OpenCV_LOADER"):
        del sys.OpenCV_LOADER


def no_camera_reason():
    """Why no camera works, as far as this computer can tell."""
    if os.name == "nt":
        return "Check that one is connected, that no other app is using it, and that Windows lets desktop apps use the camera (Settings > Privacy > Camera)."
    if sys.platform.startswith("linux"):
        found = glob.glob("/dev/video*")
        if not found:
            return "This computer doesn't see any camera (there is no /dev/video0). Check that it is connected and switched on."
        if not any(os.access(d, os.R_OK | os.W_OK) for d in found):
            return "Your account may not use the camera. Open a terminal and type: sudo usermod -aG video $USER   Then restart the computer."
    return "Check that one is connected and that no other app is using it."


# ======================================================================
#  ADD-ONS
#  Optional modules that LAN-Link can install while it is running.
#  They are loaded right after installing, so no restart is needed.
# ======================================================================
ADDONS = {     # name -> (pip package, title, what it is for, Debian and Ubuntu package)
    "crypto": ("cryptography", "Encryption", "Host and join encrypted rooms.", "python3-cryptography"),
    "pillow": ("pillow", "Pictures and screenshots", "Take screenshots, paste pictures, and preview more kinds of pictures.", "python3-pil"),
    "camera": ("opencv-python", "Camera", "Take pictures, and see and show video in lives and calls. About 50 MB.", "python3-opencv"),
    "pynput": ("pynput", "Keys that work everywhere", "The eject key and push to talk also work while another window is in front.", "python3-pynput"),
}
if sys.platform.startswith("linux"):        # these are system packages, so there is no pip package
    # The edition without windows of its own, which LAN-Link doesn't use. It needs fewer things from the system
    ADDONS["camera"] = ("opencv-python-headless", *ADDONS["camera"][1:])
    ADDONS["sound"] = ("", "Microphone and speakers", "For the live and voice messages. Many computers already have it.", "alsa-utils")
    ADDONS["mp3"] = ("", "Play MP3s", "Listen to MP3s in the chat. Many computers already have it.", "mpg123")
    ADDONS["clipboard"] = ("", "Paste pictures", "Paste a copied picture into the chat with Ctrl+V (also needs Pictures and screenshots).",
                           "wl-clipboard" if os.environ.get("WAYLAND_DISPLAY") else "xclip")
    ADDONS["files"] = ("", "Your own file window", "Choose and save files with your desktop's own file window. Most computers already have it.",
                       "kdialog" if re.search("kde|lxqt", os.environ.get("XDG_CURRENT_DESKTOP", ""), re.I) else "zenity")
_install_lock = threading.Lock()
TYPE_THIS = "open a terminal and type: "


def load_crypto():
    """Load the encryption module. Returns True when encryption can be used."""
    global HAS_CRYPTO, KNOWN_HOSTS
    if not HAS_CRYPTO:
        try:
            names = _import_crypto()
        except Exception:
            return False
        globals().update(names)
        KNOWN_HOSTS = KnownHosts()
        HAS_CRYPTO = True
    return True


def load_pynput():
    global HAS_PYNPUT, pynput_keyboard
    if not HAS_PYNPUT:
        try:
            from pynput import keyboard
        except Exception:
            return False
        pynput_keyboard = keyboard
        HAS_PYNPUT = True
    return True


def load_pillow():
    try:
        from PIL import Image, ImageGrab, ImageOps    # noqa: F401
        return True
    except Exception:
        return False


def load_addon(name):
    return bool({"crypto": load_crypto, "pynput": load_pynput, "pillow": load_pillow, "camera": load_camera_module, "sound": linux_sound_ready, "mp3": mp3_ready,
                 "clipboard": lambda: shutil.which("wl-paste") or shutil.which("xclip"),
                 "files": lambda: shutil.which("zenity") or shutil.which("kdialog")}[name]())


def addon_installed(name):
    """A quick look, without loading anything big."""
    if name == "crypto":
        return HAS_CRYPTO
    if name == "pynput":
        return HAS_PYNPUT
    if name in ("sound", "mp3", "clipboard", "files"):
        return load_addon(name)
    try:
        return name not in ADDON_ERRORS and importlib.util.find_spec({"pillow": "PIL", "camera": "cv2"}[name]) is not None
    except (ImportError, ValueError):
        return False


def linux_family():
    """The names this Linux goes by, such as {"manjaro", "arch"}. Inside Flatpak or Snap, those of the real system."""
    for path in ("/run/host/os-release", "/var/lib/snapd/hostfs/etc/os-release", "/etc/os-release", "/usr/lib/os-release"):
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                found = re.findall(r"^ID(?:_LIKE)?=(.*)$", f.read(), re.M)
        except OSError:
            continue
        return set(" ".join(found).replace('"', "").replace("'", "").lower().split())
    return set()


def package_tool():
    """(name, command) of this system's package manager. Arch also has an 'apt-get' to install, so Arch itself goes first."""
    ways = [("apt-get", ["env", "DEBIAN_FRONTEND=noninteractive", "apt-get", "install", "-y"]), ("dnf", ["dnf", "install", "-y"]),
            ("pacman", ["pacman", "-S", "--needed", "--noconfirm"]), ("zypper", ["zypper", "--non-interactive", "install"])]
    if "arch" in linux_family():
        ways.sort(key=lambda w: w[0] != "pacman")
    return next(((t, c) for t, c in ways if shutil.which(t)), (None, None))


def arch_is_old(package):
    """Arch can't add a package before everything else is updated. That is a big step, so LAN-Link never does it by itself."""
    return ("Arch can only add this after an update of the whole system. LAN-Link doesn't do that for you, because an update can also remove things, "
            "such as the X11 session of KDE Plasma. You can leave this add-on out. If you do want the update, read what it will remove before you say "
            f"yes, and {TYPE_THIS}sudo pacman -Syu --needed {package}")


def install_system_package(package):
    """Install a Linux package. The system itself asks for the password. Returns '' or what went wrong."""
    if os.path.exists("/.flatpak-info") or os.environ.get("SNAP"):
        other = ("with the AUR package thonny, or start LAN-Link without Thonny" if "arch" in linux_family() else
                 "another way, for example: sudo apt install thonny")
        return f"Thonny runs in a closed box here (Flatpak or Snap), which can't use system packages. Install Thonny {other}"
    tool, command = package_tool()
    if not tool:
        return f"install the package {package} with this system's own package manager"
    if tool == "pacman":
        by_hand = f"{TYPE_THIS}sudo pacman -S --needed {package}"
    else:
        if tool != "apt-get":
            package = package.replace("python3-pil", "python3-pillow")
        by_hand = f"{TYPE_THIS}sudo {' '.join(command[2:] if command[0] == 'env' else command)} {package}"
    packages = package.split()
    try:
        if tool == "pacman" and subprocess.run(["pacman", "-Q", *packages], capture_output=True, timeout=30, stdin=subprocess.DEVNULL).returncode == 0:
            return ""               # all there already, so no password is needed
        if tool == "pacman" and subprocess.run(["pacman", "-Qu"], capture_output=True, timeout=30, stdin=subprocess.DEVNULL).stdout.strip():
            return arch_is_old(package)         # a new package between old ones can break Arch
        if not shutil.which("pkexec"):
            return by_hand
        r = subprocess.run(["pkexec", *command, *packages], capture_output=True, text=True, errors="replace", timeout=900, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return by_hand
    if r.returncode == 126:
        return "the password question was closed"
    if r.returncode and tool == "pacman" and ("failed retrieving" in r.stderr or "target not found" in r.stderr or "could not find database" in r.stderr):
        return arch_is_old(package)
    said = [x.strip() for x in (r.stderr or r.stdout).splitlines() if "error" in x.lower()]
    if r.returncode and said:
        by_hand = f"{tool} said '{said[0][:200]}'. To do it yourself, {by_hand}"
    if r.returncode and tool == "pacman" and "unable to lock database" in r.stderr:
        return "another program is installing or updating something right now. Wait for that and try again"
    return by_hand if r.returncode else ""


def run_pip(*args):
    return subprocess.run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check", *args], capture_output=True, text=True,
                          errors="replace", timeout=900, stdin=subprocess.DEVNULL, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def run_pip_for_me(name, package):
    """For a Python that belongs to Arch: install in this person's own folder, so the system stays as it is and no password is needed."""
    what = ["--no-deps", package, "python-xlib", "six"] if name == "pynput" else [package]      # what else pynput asks for must be compiled, and isn't used
    what = ["--user", "--break-system-packages", "--only-binary", ":all:", *what]
    if name in ADDON_ERRORS:        # a broken copy of the system is there. Without this pip thinks that nothing has to be done
        what.insert(0, "--ignore-installed")
    r = run_pip(*what)
    if r.returncode and "No module named pip" in r.stderr:          # borrow one for a moment
        with tempfile.TemporaryDirectory(prefix="lan-link-pip-") as d:
            v = subprocess.run([sys.executable, "-m", "venv", d], capture_output=True, text=True, errors="replace", timeout=300, stdin=subprocess.DEVNULL)
            if v.returncode:
                return v
            r = subprocess.run([os.path.join(d, "bin", "python"), "-m", "pip", "--python", sys.executable, "install", "--disable-pip-version-check",
                                *what], capture_output=True, text=True, errors="replace", timeout=900, stdin=subprocess.DEVNULL)
    return r


def find_new_modules():
    """Let this running Python see what was just installed."""
    folder = site.getusersitepackages()
    if os.path.isdir(folder):
        sys.path[:] = [p for p in sys.path if p != folder]
        # In front of the system's own modules, where Python itself puts it too
        at = next((i for i, p in enumerate(sys.path) if os.path.basename(p) in ("site-packages", "dist-packages")), len(sys.path))
        sys.path.insert(at, folder)
    importlib.invalidate_caches()


def install_addon(name):
    """Install an add-on with pip, like Thonny's package manager does, and load it. Returns '' or what went wrong."""
    package, _title, _about, linux_package = ADDONS[name]
    with _install_lock:        # one at a time, because two pips at once can get in each other's way
        if load_addon(name):
            return ""

        def loaded():
            find_new_modules()
            if load_addon(name):
                return ""
            why = ADDON_ERRORS.get(name)
            return "it was installed, but could not be loaded" + (f": {why}" if why else ". Restart LAN-Link and try again")
        if not package:
            return install_system_package(linux_package) or loaded()
        try:
            r = run_pip(package)
        except (OSError, subprocess.SubprocessError) as e:
            return str(e)
        if not r.returncode and loaded() and name in ADDON_ERRORS:          # there already, but broken
            try:
                r = run_pip("--ignore-installed", package)
            except (OSError, subprocess.SubprocessError) as e:
                return str(e)
        if r.returncode:
            said = (r.stderr or r.stdout).strip()
            no_pip = "No module named pip" in said
            if "externally-managed" in said or no_pip and sys.platform.startswith("linux") and sys.prefix == sys.base_prefix == "/usr":
                # This Python belongs to the system
                if package_tool()[0] != "pacman":
                    return install_system_package(linux_package) or loaded()
                try:
                    r = run_pip_for_me(name, package)
                except (OSError, subprocess.SubprocessError) as e:
                    return str(e)
                said, no_pip = (r.stderr or r.stdout).strip(), False
                if not r.returncode:
                    return loaded()
            if no_pip:
                return f"this Python has no pip. In Thonny: Tools > Manage packages, search for {package}, Install"
            if "NewConnectionError" in said or "getaddrinfo" in said or "NameResolution" in said:
                return "there is no internet connection, and installing needs one"
            lines = [x for x in said.splitlines() if x.strip()]
            return next((x for x in lines if x.startswith("ERROR")), lines[-1])[:300] if lines else "pip failed"
        return loaded()


def fit_frame(cv2, frame, max_w, max_h):
    h, w = frame.shape[:2]
    share = min(1, max_w / w, max_h / h)
    return frame if share == 1 else cv2.resize(frame, (max(1, int(w * share)), max(1, int(h * share))), interpolation=cv2.INTER_AREA)


def frame_to_file(cv2, frame, max_w, max_h, kind):
    ok, out = cv2.imencode(".png" if kind == "png" else ".jpg", fit_frame(cv2, frame, max_w, max_h),
                           [] if kind == "png" else [cv2.IMWRITE_JPEG_QUALITY, 88])
    if not ok:
        raise OSError("the picture could not be made")
    return out.tobytes()


# ======================================================================
#  THE SYSTEM'S OWN FILE WINDOW ON LINUX
#  Windows and macOS already show their own. On Linux there are two ways:
#  the small programs kdialog (KDE) and zenity (GNOME and others), or the
#  desktop itself, which is asked through D-Bus. Tk's own window is last.
# ======================================================================
class DBus:
    """Just enough of D-Bus to ask the desktop something and hear the answer."""
    ALIGN = {"y": 1, "g": 1, "v": 1, "n": 2, "q": 2, "b": 4, "i": 4, "u": 4, "s": 4, "o": 4, "a": 4, "x": 8, "t": 8, "d": 8, "(": 8, "{": 8}
    NUMBERS = {"y": "B", "n": "h", "q": "H", "b": "I", "i": "i", "u": "I", "x": "q", "t": "Q", "d": "d"}

    def __init__(self):
        found = re.search(r"unix:(path|abstract)=([^,;]+)", os.environ.get("DBUS_SESSION_BUS_ADDRESS", ""))
        where = unquote_to_bytes(found[2]) if found else f"/run/user/{os.getuid()}/bus".encode()
        self.serial, self.data = 0, b""
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            self.sock.settimeout(3)
            self.sock.connect(b"\0" + where if found and found[1] == "abstract" else where)
            self.sock.sendall(b"\0AUTH EXTERNAL " + str(os.getuid()).encode().hex().encode() + b"\r\n")
            if not self.sock.recv(1024).startswith(b"OK"):
                raise OSError("the desktop did not let LAN-Link in")
            self.sock.sendall(b"BEGIN\r\n")
            self.call("org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", "Hello")
        except BaseException:
            self.sock.close()
            raise

    @classmethod
    def _one(cls, sig):
        """The first complete type of a signature."""
        if sig[0] == "a":
            return "a" + cls._one(sig[1:])
        if sig[0] not in "({":
            return sig[0]
        depth = 0
        for i, c in enumerate(sig):
            depth += (c in "({") - (c in ")}")
            if not depth:
                return sig[:i + 1]
        raise ValueError("bad signature")

    @classmethod
    def _split(cls, sig):
        out = []
        while sig:
            out.append(cls._one(sig))
            sig = sig[len(out[-1]):]
        return out

    def _put(self, out, sig, value):
        kind = sig[0]
        out += bytes(-len(out) % self.ALIGN[kind])
        if kind in self.NUMBERS:
            out += struct.pack("<" + self.NUMBERS[kind], value)
        elif kind in "sog":
            raw = value.encode("utf-8", "surrogateescape")
            out += (bytes([len(raw)]) if kind == "g" else struct.pack("<I", len(raw))) + raw + b"\0"
        elif kind == "v":               # given as (signature, value)
            self._put(out, "g", value[0])
            self._put(out, *value)
        elif kind == "a":
            at, item = len(out), sig[1:]
            out += bytes(4)
            out += bytes(-len(out) % self.ALIGN[item[0]])
            start = len(out)
            for x in value.items() if isinstance(value, dict) else value:
                self._put(out, item, x)
            out[at:at + 4] = struct.pack("<I", len(out) - start)
        else:
            for part, x in zip(self._split(sig[1:-1]), value):
                self._put(out, part, x)

    def _get(self, data, at, sig, order):
        """(value, where the next one starts)"""
        kind = sig[0]
        at += -at % self.ALIGN[kind]
        if kind in self.NUMBERS:
            form = order + self.NUMBERS[kind]
            return struct.unpack_from(form, data, at)[0], at + struct.calcsize(form)
        if kind in "sog":
            size, at = (data[at], at + 1) if kind == "g" else (struct.unpack_from(order + "I", data, at)[0], at + 4)
            return data[at:at + size].decode("utf-8", "surrogateescape"), at + size + 1
        if kind == "v":
            inner, at = self._get(data, at, "g", order)
            return self._get(data, at, inner, order)
        if kind == "a":
            size, item = struct.unpack_from(order + "I", data, at)[0], sig[1:]
            at += 4
            at += -at % self.ALIGN[item[0]]
            end, out = at + size, []
            while at < end:
                x, at = self._get(data, at, item, order)
                out.append(x)
            return (dict(out) if item[0] == "{" else out), at
        out = []
        for part in self._split(sig[1:-1]):
            x, at = self._get(data, at, part, order)
            out.append(x)
        return tuple(out), at

    def _read(self):
        """The next message as (kind, fields, values), or None when nothing came in time."""
        while True:
            if len(self.data) >= 16:
                order = "<" if self.data[:1] == b"l" else ">"
                body, _serial, fields = struct.unpack_from(order + "III", self.data, 4)
                start = 16 + fields + -fields % 8
                if len(self.data) >= start + body:
                    message, self.data = self.data[:start + body], self.data[start + body:]
                    head = dict(self._get(message, 12, "a(yv)", order)[0])
                    values, at = [], 0
                    for part in self._split(head.get(8, "")):
                        x, at = self._get(message[start:], at, part, order)
                        values.append(x)
                    return message[1], head, values
            try:
                more = self.sock.recv(65536)
            except socket.timeout:
                return None
            if not more:
                raise OSError("the desktop hung up")
            self.data += more

    def call(self, name, path, interface, member, sig="", *values, wait=8):
        self.serial += 1
        body, out = bytearray(), bytearray(b"l\1\0\1")
        for part, x in zip(self._split(sig), values):
            self._put(body, part, x)
        out += struct.pack("<II", len(body), self.serial)
        fields = [(1, ("o", path)), (2, ("s", interface)), (3, ("s", member)), (6, ("s", name))] + ([(8, ("g", sig))] if sig else [])
        self._put(out, "a(yv)", fields)
        out += bytes(-len(out) % 8)
        self.sock.settimeout(wait)
        self.sock.sendall(out + body)
        self.early, until = [], time.monotonic() + wait
        while time.monotonic() < until:
            got = self._read()
            if got and got[0] in (2, 3) and got[1].get(5) == self.serial:
                if got[0] == 3:
                    raise OSError(str(got[2][0]) if got[2] else "the desktop said no")
                return got[2]
            if got:
                self.early.append(got)          # a signal that came before the answer
        raise OSError("the desktop did not answer")

    def signal(self, path, member, stopped):
        """Wait for a signal, as long as it takes. None when 'stopped' says so."""
        self.sock.settimeout(0.2)
        while not stopped():
            got = self.early.pop(0) if self.early else self._read()
            if got and got[0] == 4 and got[1].get(1) == path and got[1].get(3) == member:
                return got[2]
        return None

    def close(self):
        self.sock.close()


def file_uri(path):
    return "file://" + quote(os.fsencode(os.path.abspath(path)))


def pick_with_desktop(how, title, types, start, name, stopped):
    """Ask the desktop's portal. That also works inside Flatpak and Snap. A list of paths, empty when cancelled."""
    bus = DBus()
    try:
        bus.call("org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", "AddMatch", "s",
                 "type='signal',interface='org.freedesktop.portal.Request',member='Response'")
        options = {"modal": ("b", True), "current_folder": ("ay", os.fsencode(start) + b"\0")}
        if types:
            options["filters"] = ("a(sa(us))", [(label, [(0, p) for p in patterns]) for label, patterns in types])
        if how == "asksaveasfilename":
            options["current_name"] = ("s", name)
        elif how == "askdirectory":
            options["directory"] = ("b", True)
        elif how == "askopenfilenames":
            options["multiple"] = ("b", True)
        path = bus.call("org.freedesktop.portal.Desktop", "/org/freedesktop/portal/desktop", "org.freedesktop.portal.FileChooser",
                        "SaveFile" if how == "asksaveasfilename" else "OpenFile", "ssa{sv}", "", title, options)[0]
        answer = bus.signal(path, "Response", stopped)
        if answer is None or answer[0] == 1:
            return []
        if answer[0]:
            raise OSError("the desktop could not show its file window")
        return [os.fsdecode(unquote_to_bytes(u[7:])) for u in answer[1].get("uris", []) if u.startswith("file://")]
    finally:
        bus.close()             # if its window is still open, this closes it


def pick_with_program(tool, how, title, types, start, name, stopped):
    """The same with kdialog or zenity."""
    place = os.path.join(start, name)
    if tool == "kdialog":
        command = [tool, "--title", title]
        command += {"askopenfilename": ["--getopenfilename", place], "askopenfilenames": ["--multiple", "--separate-output", "--getopenfilename", place],
                    "asksaveasfilename": ["--getsavefilename", place], "askdirectory": ["--getexistingdirectory", start]}[how]
        if types:
            command.append("\n".join(f"{label} ({' '.join(patterns)})" for label, patterns in types))
    else:
        command = [tool, "--file-selection", f"--title={title}", f"--filename={place if name else os.path.join(start, '')}"]
        command += {"askopenfilenames": ["--multiple", "--separator=\n"], "asksaveasfilename": ["--save", "--confirm-overwrite"],
                    "askdirectory": ["--directory"]}.get(how, [])
        command += [f"--file-filter={label} | {' '.join(patterns)}" for label, patterns in types]
    p = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    while True:
        try:
            out = p.communicate(timeout=0.2)[0]
            break
        except subprocess.TimeoutExpired:
            if stopped():
                p.terminate()
                p.communicate()
                return []
    if p.returncode not in (0, 1):
        raise OSError(f"{tool} did not work")
    return [os.fsdecode(line) for line in out.split(b"\n") if line.startswith(b"/")] if p.returncode == 0 else []


_no_picker = set()          # ways that did not work on this computer


def pick_on_linux(how, title, types, start, name, stopped):
    """A list of paths, empty when cancelled, or None when this computer has no file window of its own."""
    ways = ["kdialog", "desktop", "zenity"] if re.search("kde|lxqt", os.environ.get("XDG_CURRENT_DESKTOP", ""), re.I) else ["desktop", "zenity", "kdialog"]
    for way in ways:
        if way in _no_picker or way != "desktop" and not shutil.which(way):
            continue
        try:
            if way == "desktop":
                return pick_with_desktop(how, title, types, start, name, stopped)
            return pick_with_program(way, how, title, types, start, name, stopped)
        except (OSError, ValueError, LookupError, struct.error, subprocess.SubprocessError):
            _no_picker.add(way)
            if stopped():
                return []
    return None


def show_in_file_manager(path):
    """Open the system's own file manager, with this file selected where possible. Returns '' or what went wrong."""
    path = os.path.abspath(path)
    folder, there = os.path.dirname(path), os.path.exists(path)
    try:
        if os.name == "nt":
            if there:
                subprocess.Popen(f'explorer /select,"{path}"')
            else:
                os.startfile(folder)
            return ""
        if sys.platform == "darwin":
            subprocess.Popen(["open", "-R", path] if there else ["open", folder])
            return ""
        try:
            bus = DBus()
            try:
                bus.call("org.freedesktop.FileManager1", "/org/freedesktop/FileManager1", "org.freedesktop.FileManager1",
                         "ShowItems" if there else "ShowFolders", "ass", [file_uri(path if there else folder)], "")
                return ""
            finally:
                bus.close()
        except (OSError, ValueError, LookupError, struct.error):
            pass                    # this file manager can't be asked, but it can be started
        for command in (["xdg-open", folder], ["gio", "open", folder]):
            if shutil.which(command[0]):
                p = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                try:
                    if p.wait(4) == 0:
                        return ""
                except subprocess.TimeoutExpired:
                    return ""       # it is still running, so it is the file manager itself
        return f"no file manager was found. The folder is {folder}"
    except OSError as e:
        return str(e)


class Camera:
    """Reads one camera in the background. The newest picture is always in 'frame'."""

    def __init__(self, cv2, index, size=(1280, 720)):
        self.cv2, self.index, self.size = cv2, index, size
        self.frame, self.error = None, ""
        self.stopping = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _open(self):
        cv2 = self.cv2
        for backend in ((cv2.CAP_DSHOW, cv2.CAP_MSMF) if os.name == "nt" else (cv2.CAP_V4L2, cv2.CAP_ANY) if sys.platform.startswith("linux") else (cv2.CAP_ANY,)):
            cap = cv2.VideoCapture(self.index, backend)
            if cap.isOpened():
                cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.size[0])
                cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.size[1])
                for _ in range(20):         # some cameras need a moment before the first picture
                    if self.stopping.is_set():
                        break
                    good, frame = cap.read()
                    if good:
                        self.frame = frame
                        return cap
                    time.sleep(0.05)
            cap.release()
            if self.stopping.is_set():
                break
        return None

    def _run(self):
        cap = None
        try:
            cap = self._open()
            if cap is None:
                self.error = "no picture"
                return
            misses = 0
            while not self.stopping.is_set():
                good, frame = cap.read()
                if good:
                    self.frame, misses = frame, 0
                else:
                    misses += 1
                    if misses > 40:
                        self.error = "the camera stopped"
                        return
                time.sleep(0.02)
        except Exception as e:
            self.error = str(e)
        finally:
            if cap is not None:
                cap.release()        # turns the camera light off


class LiveVideo:
    """Video in a live or call: sends my camera, and unpacks what the others send."""
    LEVELS = ((640, 62), (640, 45), (480, 45), (320, 40))      # size and quality. Steps down when the network is slow
    PICTURES = 15                                              # in a second

    def __init__(self, uid):
        self.uid = uid
        self.cam = self.media = None    # my camera, and where its pictures go
        self.size = (320, 240)          # how big one picture is on the screen
        self.pictures = {}              # uid -> (number, width, height, the picture for Tk)
        self.blind = False              # there is nothing on this computer that can read the pictures
        self.level, self._new, self._count = 0, {}, 0
        self.stopping, self._wake = threading.Event(), threading.Event()
        for work in (self._unpack, self._send):
            threading.Thread(target=work, daemon=True).start()

    def feed(self, uid, data):
        self._new[uid] = data
        self._wake.set()

    def _send(self):
        last, slow, next_at = None, 0.0, 0.0
        while not self.stopping.wait(max(0.005, next_at - time.perf_counter())):
            next_at = max(next_at + 1 / self.PICTURES, time.perf_counter())
            cam = self.cam
            frame = cam.frame if cam else None
            if frame is None or frame is last or cam.stopping.is_set():
                continue
            last, cv2 = frame, cam.cv2
            try:
                side, quality = self.LEVELS[self.level]
                small = fit_frame(cv2, frame, side, side)
                self._new[self.uid] = cv2.flip(small, 1)         # I see myself like in a mirror
                self._wake.set()
                good, out = cv2.imencode(".jpg", small, [cv2.IMWRITE_JPEG_QUALITY, quality])
                media = self.media
                if not good or len(out) > MAX_MEDIA or not media:
                    continue
                begin = time.perf_counter()
                media.send("v", out.tobytes())
                slow = slow * 0.9 + (time.perf_counter() - begin) * 0.1
                if slow > 0.06 and self.level < len(self.LEVELS) - 1:
                    self.level, slow = self.level + 1, 0.02
                elif slow < 0.002 and self.level and self._count % 300 == 0:
                    self.level -= 1                              # the network is fine again
            except Exception:
                continue

    def _unpack(self):
        looked = 0.0
        while not self.stopping.is_set():
            if not self._wake.wait(0.5):
                continue
            self._wake.clear()
            cv2 = _camera_module
            if cv2 is None and time.time() - looked > 3:         # also finds an add-on that was just installed
                looked = time.time()
                cv2 = load_camera_module()
                self.blind = cv2 is None and not load_pillow()
            for uid in list(self._new):
                data = self._new.pop(uid, None)
                try:
                    picture = self._for_screen(cv2, data)
                except Exception:
                    continue                 # a broken picture is skipped
                if picture:
                    self._count += 1
                    self.pictures[uid] = (self._count,) + picture

    def _for_screen(self, cv2, data):
        """(width, height, bytes for Tk) in the size of the window."""
        if isinstance(data, bytes):
            size = jpeg_size(data)
            if not size or not 0 < size[0] <= 1280 or not 0 < size[1] <= 1280:
                return None
        most_w, most_h = self.size
        if cv2:
            if isinstance(data, bytes):
                import numpy
                data = cv2.imdecode(numpy.frombuffer(data, numpy.uint8), cv2.IMREAD_COLOR)
            h, w = data.shape[:2]
            share = min(2.5, most_w / w, most_h / h)
            w, h = max(1, int(w * share)), max(1, int(h * share))
            raw = cv2.cvtColor(cv2.resize(data, (w, h)), cv2.COLOR_BGR2RGB).tobytes()
        elif self.blind:
            return None
        else:
            from PIL import Image
            with Image.open(io.BytesIO(data), formats=("JPEG",)) as im:
                w, h = im.size
                share = min(2.5, most_w / w, most_h / h)
                w, h = max(1, int(w * share)), max(1, int(h * share))
                raw = im.convert("RGB").resize((w, h)).tobytes()
        return w, h, b"P6 %d %d 255\n" % (w, h) + raw

    def stop(self):
        self.stopping.set()
        self._wake.set()


def ring_sound():
    """A short ring as a .wav file."""
    path = os.path.join(tempfile.mkdtemp(prefix="lan-link-"), "ring.wav")
    sound = array.array("h")
    for i in range(int(VOICE_RATE * 1.1)):
        t = i / VOICE_RATE
        on = (t % 0.55) < 0.4
        sound.append(int(7000 * min(1, (t % 0.55) * 60, (0.4 - t % 0.55) * 60) * (math.sin(t * 2765) + math.sin(t * 3016)) / 2) if on else 0)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(VOICE_RATE)
        w.writeframes(sound.tobytes())
    return path


def message_label(m):
    """A few words for messages that have no text of their own."""
    return {"voice": "voice message", "photo": "a picture", "game": "a game", "file": (m.get("file") or {}).get("name", "")}.get(m["kind"], "")


def human_size(n):
    n = float(max(0, n))
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{int(n)} B" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def safe_filename(name):
    """A file name that came from another computer, made safe to use on this one."""
    name = os.path.basename(str(name).replace("\\", "/"))
    name = re.sub(r'[\x00-\x1f\x7f<>:"/\\|?*]', "_", name).strip(" .")
    if re.fullmatch(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\..*)?", name):
        name = "_" + name
    return name[:150] or "file"


def clean_username(name):
    """Names have no spaces or colons, so commands like /msg can always target them."""
    name = re.sub(r"[\x00-\x1f\x7f:|,@]", "", str(name)).strip()
    return re.sub(r"\s+", "_", name)[:24]


def valid_thumbnail(b64):
    """True for a small PNG no bigger than 240x240 (previews arrive from other computers)."""
    if not isinstance(b64, str) or not b64 or len(b64) > MAX_THUMB_B64:
        return False
    try:
        raw = base64.b64decode(b64, validate=True)
    except ValueError:
        return False
    if raw[:8] != b"\x89PNG\r\n\x1a\n" or raw[12:16] != b"IHDR" or len(raw) < 24:
        return False
    w, h = struct.unpack(">II", raw[16:24])
    return 0 < w <= 240 and 0 < h <= 240


class Settings:
    """Preferences kept in ~/.lan-link/settings.json. Passwords are never saved."""
    DEFAULTS = {
        "username": "", "room_name": "My Room", "ui_mode": 6, "font_size": 10,
        "sound": True, "popups": True, "popups_all": False, "auto_reconnect": True,
        "send_typing": True, "eject_key": "alt", "eject_level": 0,
        "download_dir": "", "geometry": "",
        "nudges": True, "remember_room": False, "custom_theme": {}, "microphone": "", "no_hum": True, "live_limit": 0, "file_limit": 0, "host_helps": True, "move_timer": True, "pop_top": True, "talk_mode": "live", "talk_key": "f8", "camera": 0, "system_chat": True,
    }

    def __init__(self):
        d = _config_dir()
        self.path = os.path.join(d, "settings.json") if d else None
        self.data = dict(self.DEFAULTS)
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            for k, default in self.DEFAULTS.items():
                if k in loaded and type(loaded[k]) is type(default):
                    self.data[k] = loaded[k]
        except (OSError, ValueError, TypeError):
            pass
        mine = self.data["custom_theme"]
        if all(re.fullmatch(r"#[0-9a-fA-F]{6}", str(mine.get(k))) for k, _ in ChatApp.CUSTOM_PARTS):
            THEMES[9] = custom_theme(mine)
        if self.data["ui_mode"] not in THEMES:
            self.data["ui_mode"] = 6
        if self.data["talk_mode"] not in ("live", "push"):
            self.data["talk_mode"] = "live"
        if self.data["eject_key"] not in EJECT_KEYS:
            self.data["eject_key"] = "alt"
        self.data["font_size"] = min(24, max(7, self.data["font_size"]))
        self.data["eject_level"] = min(3, max(0, self.data["eject_level"]))

    def __getitem__(self, key):
        return self.data[key]

    def __setitem__(self, key, value):
        self.data[key] = value

    def save(self):
        if not self.path:
            return
        try:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2)
            os.replace(tmp, self.path)
        except OSError:
            pass


# ======================================================================
#  PONG AND POOL (V3.5.0)
#  The room works out where everything goes, so nobody can cheat and both
#  players always see the same game.
# ======================================================================
PONG_W, PONG_H, PONG_PAD, PONG_BALL, PONG_GOAL = 800, 500, 90, 9, 7
PONG_X = (28, PONG_W - 28)         # where the two bats stand


MOVE_SECONDS = 60         # how long a move in a game may take


def new_pong():
    return {"ball": [PONG_W / 2, PONG_H / 2, 0.0, 0.0], "pads": [PONG_H / 2, PONG_H / 2], "score": [0, 0], "wait": 3.0, "moved": [time.time() + 3] * 2,
            "to": secrets.randbelow(2)}


def pong_step(p, dt):
    """Move the ball for dt seconds. Returns the seat (0 or 1) that scored, or None."""
    if p["wait"] > 0:
        p["wait"] -= dt
        if p["wait"] <= 0:
            angle = (secrets.randbelow(100) - 50) / 100
            p["ball"] = [PONG_W / 2, PONG_H / 2, (1 if p["to"] else -1) * 360 * math.cos(angle), 360 * math.sin(angle)]
        return None
    while dt > 0:
        step = min(dt, 0.004)
        dt -= step
        x, y, vx, vy = p["ball"]
        nx, ny = x + vx * step, y + vy * step
        if ny < PONG_BALL or ny > PONG_H - PONG_BALL:
            vy = abs(vy) if ny < PONG_BALL else -abs(vy)
            ny = min(PONG_H - PONG_BALL, max(PONG_BALL, ny))
        seat = 0 if vx < 0 else 1
        face = PONG_X[seat] + (PONG_BALL + 6) * (1 if seat == 0 else -1)
        if (x - face) * (nx - face) <= 0 and x != nx and abs(ny - p["pads"][seat]) <= PONG_PAD / 2 + PONG_BALL:
            speed = min(1000, math.hypot(vx, vy) * 1.06)       # a little faster with every hit
            angle = max(-1, min(1, (ny - p["pads"][seat]) / (PONG_PAD / 2))) * 0.95
            vx, vy = (1 if seat == 0 else -1) * speed * math.cos(angle), speed * math.sin(angle)
            nx = face
        p["ball"] = [nx, ny, vx, vy]
        if nx < -20 or nx > PONG_W + 20:
            winner = 1 if nx < 0 else 0
            p["score"][winner] += 1
            p.update(wait=1.4, to=1 - winner, ball=[PONG_W / 2, PONG_H / 2, 0.0, 0.0])
            return winner
    return None


POOL_W, POOL_H, POOL_R = 800, 400, 11
POOL_POCKETS = [(-5, -5), (POOL_W / 2, -12), (POOL_W + 5, -5), (-5, POOL_H + 5), (POOL_W / 2, POOL_H + 12), (POOL_W + 5, POOL_H + 5)]
POOL_SPEED = 3100
POOL_FILM = 60           # pictures a second


def _pool_rails():
    """The cushions as straight pieces. They stop at the pockets, where short slanted pieces form the jaws."""
    c, m, out = 28, 26, []
    half = POOL_W / 2
    for y, up in ((0, -1), (POOL_H, 1)):
        out += [(c, y, half - m, y), (half + m, y, POOL_W - c, y),
                (half - m, y, half - m + 5, y + up * 16), (half + m, y, half + m - 5, y + up * 16),
                (c, y, c - 14, y + up * 12), (POOL_W - c, y, POOL_W - c + 14, y + up * 12)]
    for x, way in ((0, -1), (POOL_W, 1)):
        out += [(x, c, x, POOL_H - c), (x, c, x + way * 12, c - 14), (x, POOL_H - c, x + way * 12, POOL_H - c + 14)]
    return out


POOL_RAILS = _pool_rails()


def new_pool():
    """Ball number -> [x, y]. 0 is the white ball, 1-7 are solids, 8 is black, 9-15 are stripes."""
    mix = secrets.SystemRandom()
    solids, stripes = mix.sample(range(1, 8), 7), mix.sample(range(9, 16), 7)
    corners = [solids.pop(), stripes.pop()]
    mix.shuffle(corners)
    rest = solids + stripes
    mix.shuffle(rest)
    order = rest[:4] + [8] + rest[4:9] + [corners[0]] + rest[9:12] + [corners[1]]
    balls, i = {0: [POOL_W * 0.25, POOL_H / 2]}, 0
    for row in range(5):
        for k in range(row + 1):        # tiny gaps that differ, so no two breaks are the same
            balls[order[i]] = [POOL_W * 0.7 + row * 19.2 + mix.uniform(0, 0.12), POOL_H / 2 + (k - row / 2) * 22.15 + mix.uniform(-0.06, 0.06)]
            i += 1
    return balls


def pool_spot(balls, x, y, ignore=0):
    """Whether a ball fits here."""
    return (POOL_R <= x <= POOL_W - POOL_R and POOL_R <= y <= POOL_H - POOL_R and
            all(n == ignore or math.hypot(x - b[0], y - b[1]) >= POOL_R * 2 for n, b in balls.items()))


def pool_shot(balls, angle, power, side=0.0, top=0.0):
    """Play a shot. side and top (-1 to 1) say where the cue hits the white ball.

    Every ball slides first and then rolls, as on a real table. That is what makes the white
    ball stop, follow or come back after it hits another one. Hits are worked out one by one at
    the exact moment they happen, so a full rack breaks open and thin cuts leave at the right angle.
    Returns (balls afterwards, numbers that went in, first ball hit or None, pictures for the film).
    """
    # x, y, speed x, speed y, roll x, roll y (how fast the turning ball would travel), side spin
    pos = {n: [b[0], b[1], 0.0, 0.0, 0.0, 0.0, 0.0] for n, b in balls.items()}
    speed = POOL_SPEED * (0.2 * power + 0.8 * power * power)
    w = pos[0]
    w[2], w[3] = math.cos(angle) * speed, math.sin(angle) * speed
    w[4], w[5], w[6] = w[2] * top * 1.25, w[3] * top * 1.25, side * speed * 0.6
    sunk, first, film = [], None, []
    size, near = POOL_R * 2, POOL_R + 1
    every = 480 // POOL_FILM
    for tick in range(480 * 18):
        moving = [n for n, b in pos.items() if b[2] or b[3] or b[4] or b[5]]
        if tick % every == 0 or not moving:
            film.append([v for n in balls for v in ((round(pos[n][0] * 10), round(pos[n][1] * 10)) if n in pos else (-999, -999))])
        if not moving:
            break
        fastest = max(pos[n][2] ** 2 + pos[n][3] ** 2 for n in moving)
        parts = 3 if fastest > 1600 ** 2 else 2 if fastest > 700 ** 2 else 1       # smaller steps for fast balls
        for part in range(parts):
            step = 1 / 480 / parts
            slide, roll = 560 * step, 58 * step
            if part:
                moving = [n for n, b in pos.items() if b[2] or b[3] or b[4] or b[5]]
            for n in moving:
                b = pos[n]
                sx, sy = b[2] - b[4], b[3] - b[5]
                slip = math.hypot(sx, sy)
                if slip > slide * 3.5:          # sliding: the cloth slows the ball and makes it turn
                    fx, fy = sx / slip * slide, sy / slip * slide
                    b[2] -= fx
                    b[3] -= fy
                    b[4] += fx * 2.5
                    b[5] += fy * 2.5
                else:                           # rolling
                    vx, vy = (b[2] * 5 + b[4] * 2) / 7, (b[3] * 5 + b[5] * 2) / 7
                    v = math.hypot(vx, vy)
                    keep = max(0.0, v - roll - v * 0.12 * step) / v if v > 2.5 else 0.0
                    b[2] = b[4] = vx * keep
                    b[3] = b[5] = vy * keep
                b[6] *= 1 - 0.6 * step
            # Move to the next hit, work it out, and go on until this moment is over
            left = step
            for _ in range(80):
                soon, pair, seen = left, None, set()
                for n in moving:
                    x, y, vx, vy = pos[n][:4]
                    seen.add(n)
                    for m, b in pos.items():
                        dx = b[0] - x
                        if dx > 40 or dx < -40 or m in seen:
                            continue
                        dy = b[1] - y
                        if dy > 40 or dy < -40:
                            continue
                        rx, ry = b[2] - vx, b[3] - vy
                        rd = rx * dx + ry * dy
                        if rd > -0.2:           # not getting closer
                            continue
                        gap = dx * dx + dy * dy - size * size
                        rr = rx * rx + ry * ry
                        root = rd * rd - rr * gap
                        if gap > 0 and root <= 0:
                            continue
                        when = max(0.0, (-rd - math.sqrt(root)) / rr) if gap > 0 else 0.0
                        if when < soon:
                            soon, pair = when, (n, m)
                for n in moving:
                    b = pos[n]
                    b[0] += b[2] * soon
                    b[1] += b[3] * soon
                left -= soon
                if pair is None:
                    break
                if first is None and 0 in pair:
                    first = pair[0] or pair[1]
                a, b = pos[pair[0]], pos[pair[1]]
                dx, dy = b[0] - a[0], b[1] - a[1]
                d = math.hypot(dx, dy) or 1.0
                nx, ny = dx / d, dy / d
                rx, ry = a[2] - b[2], a[3] - b[3]
                hit = rx * nx + ry * ny
                hit *= 0.99 if hit > 8 else 0.5        # nearly all the speed carries over; a very soft touch doesn't bounce
                # The balls also rub: a cut or side spin pushes the other ball a little off its line
                rub = ry * nx - rx * ny + a[6] + b[6]
                rub = max(-0.06 * hit, min(0.06 * hit, rub / 7))
                ix, iy = nx * hit - ny * rub, ny * hit + nx * rub
                a[2] -= ix
                a[3] -= iy
                b[2] += ix
                b[3] += iy
                b[4] += ix * 0.45       # it starts turning at once, so the cloth takes less of its speed
                b[5] += iy * 0.45
                a[6] -= rub * 2.5
                b[6] -= rub * 2.5
                for n in pair:
                    if n not in moving:
                        moving.append(n)
            for n in moving:
                b = pos[n]
                x, y = b[0], b[1]
                if near <= x <= POOL_W - near and near <= y <= POOL_H - near:
                    continue
                if (any((x - px) ** 2 + (y - py) ** 2 < (400 if px != POOL_W / 2 else 256) for px, py in POOL_POCKETS)
                        or not (-9 <= x <= POOL_W + 9 and -9 <= y <= POOL_H + 9)):
                    sunk.append(n)
                    del pos[n]
                    continue
                for x1, y1, x2, y2 in POOL_RAILS:
                    ex, ey = x2 - x1, y2 - y1
                    k = max(0.0, min(1.0, ((b[0] - x1) * ex + (b[1] - y1) * ey) / (ex * ex + ey * ey)))
                    nx, ny = b[0] - x1 - ex * k, b[1] - y1 - ey * k
                    d = math.hypot(nx, ny)
                    if d >= POOL_R or d == 0:
                        continue
                    nx, ny = nx / d, ny / d
                    b[0] += nx * (POOL_R - d)
                    b[1] += ny * (POOL_R - d)
                    v = b[2] * nx + b[3] * ny
                    if v >= 0:
                        continue
                    bounce = 0.87 - 0.15 * min(1.0, -v / 2000)       # hard shots lose more in the cushion
                    tx, ty = -ny, nx
                    along = b[2] * tx + b[3] * ty
                    grip = max(-0.2 * -v, min(0.2 * -v, (b[6] - along) * 2 / 7))
                    along += grip
                    b[6] -= grip * 2.5
                    b[2], b[3] = nx * -v * bounce + tx * along, ny * -v * bounce + ty * along
                    rn, rt = b[4] * nx + b[5] * ny, b[4] * tx + b[5] * ty
                    rn *= -0.45
                    b[4], b[5] = nx * rn + tx * rt, ny * rn + ty * rt
            # A cushion can push a ball into its neighbour, so lay those side by side again
            for n in moving:
                a = pos.get(n)
                for m, b in pos.items() if a else ():
                    dx, dy = b[0] - a[0], b[1] - a[1]
                    if m != n and -size < dx < size and -size < dy < size and 0 < dx * dx + dy * dy < (size - 0.02) ** 2:
                        d = math.hypot(dx, dy)
                        push = (size - d) / 2 / d
                        a[0] -= dx * push
                        a[1] -= dy * push
                        b[0] += dx * push
                        b[1] += dy * push
    after = {n: [min(POOL_W - POOL_R, max(POOL_R, b[0])), min(POOL_H - POOL_R, max(POOL_R, b[1]))] for n, b in pos.items()}
    for _ in range(20):         # a ball taken back from the edge of a pocket may need some room
        close = [(a, b) for n, a in after.items() for m, b in after.items() if n < m and math.dist(a, b) < size - 0.02]
        for a, b in close:
            d = math.dist(a, b) or 1.0
            px, py = (b[0] - a[0]) / d * (size - d) / 2, (b[1] - a[1]) / d * (size - d) / 2
            for q, way in ((a, -1), (b, 1)):
                q[0] = min(POOL_W - POOL_R, max(POOL_R, q[0] + px * way))
                q[1] = min(POOL_H - POOL_R, max(POOL_R, q[1] + py * way))
        if not close:
            break
    return {n: [round(x, 2), round(y, 2)] for n, (x, y) in after.items()}, sunk, first, film


# Snake: a game for one, which others can watch
SNAKE_W, SNAKE_H = 24, 18
SNAKE_WAYS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}


def new_snake(best=0):
    y = SNAKE_H // 2
    b = {"cells": [y * SNAKE_W + x for x in (6, 5, 4)], "way": "right", "turns": [], "food": 0, "on": False, "best": best, "next": 0.0}
    snake_food(b)
    return b


def snake_food(b):
    free = [c for c in range(SNAKE_W * SNAKE_H) if c not in b["cells"]]
    b["food"] = secrets.choice(free) if free else -1


def snake_turn(b, way):
    last = b["turns"][-1] if b["turns"] else b["way"]
    if way in SNAKE_WAYS and way != last and SNAKE_WAYS[way][0] + SNAKE_WAYS[last][0] and len(b["turns"]) < 3:
        b["turns"].append(way)


def snake_step(b):
    """One step. The snake stops when it hits the wall or itself."""
    if b["turns"]:
        b["way"] = b["turns"].pop(0)
    dx, dy = SNAKE_WAYS[b["way"]]
    y, x = divmod(b["cells"][0], SNAKE_W)
    x, y = x + dx, y + dy
    head = y * SNAKE_W + x
    eats = head == b["food"]
    if not (0 <= x < SNAKE_W and 0 <= y < SNAKE_H) or head in (b["cells"] if eats else b["cells"][:-1]):
        b["on"] = False
    else:
        b["cells"].insert(0, head)
        if eats:
            snake_food(b)
        else:
            b["cells"].pop()
        if b["food"] < 0:
            b["on"] = False         # the board is full
    b["best"] = max(b["best"], len(b["cells"]))


def pool_rules(g, seat, after, sunk, first):
    """Apply 8-ball rules after a shot. Returns (winning seat or None, text)."""
    group = g["groups"][seat]
    mine = lambda n, who=group: n != 8 and n != 0 and (n < 8) == (who == "solids")
    left = [n for n in g["balls"] if n not in (0, 8) and group and mine(n)]
    opening = not g["broken"]
    g["broken"] = True
    if first is None:
        foul = "no ball was hit"
    elif 0 in sunk:
        foul = "the white ball went in"
    elif group and left and not mine(first):
        foul = f"{'the black ball' if first == 8 else 'the wrong ball'} was hit first"
    elif group and not left and first != 8:
        foul = "the black ball had to be hit first"
    elif not group and first == 8 and not opening:
        foul = "the black ball was hit first"
    else:
        foul = ""
    if 8 in sunk:
        if opening:
            spot = next((x for x in range(int(POOL_W * 0.7), int(POOL_W - POOL_R)) if pool_spot(after, x, POOL_H / 2, 8)), POOL_W // 2)
            after[8] = [spot, POOL_H / 2]
        elif group and not left and not foul:
            return seat, "potted the black ball"
        else:
            return 1 - seat, "the black ball went in too early" if not foul or left or not group else f"the black ball went in, but {foul}"
    good = [n for n in sunk if n not in (0, 8)]
    if not group and good and not opening and not foul:
        g["groups"][seat] = "solids" if good[0] < 8 else "stripes"
        g["groups"][1 - seat] = "stripes" if good[0] < 8 else "solids"
        good = [n for n in good if (n < 8) == (good[0] < 8)]
    elif group:
        good = [n for n in good if mine(n)]
    g["balls"] = after
    g["hand"] = bool(foul)
    if 0 not in after:
        after[0] = next([x, y] for x in range(int(POOL_W * 0.25), POOL_W - POOL_R, 5) for y in (POOL_H / 2, 60, 340) if pool_spot(after, x, y))
    if foul or not good:
        g["turn"] = 1 - seat
    return None, f"Foul: {foul}. The white ball can be placed anywhere." if foul else ""


# Small drawn icons for the buttons by the message box, because Windows shows some emoji far too small
def _arc(cx, cy, r, start, end):
    n = max(4, int(abs(end - start) / 15))
    return [(cx + r * math.cos(math.radians(start + (end - start) * i / n)), cy + r * math.sin(math.radians(start + (end - start) * i / n)))
            for i in range(n + 1)]


ICONS = {     # lines on a 24 x 24 grid
    "clip": [[(21.4, 11.05), (12.25, 20.24)] + _arc(8, 16, 6, 45, 225) + [(12.95, 2.56)] + _arc(15.78, 5.39, 4, 225, 405) +
             [(9.41, 17.41)] + _arc(8, 16, 2, 45, 225) + [(15.07, 6.1)]],
    "smile": [_arc(12, 12, 10, 0, 360), _arc(12, 12.5, 5, 25, 155), [(9, 9), (9, 9.4)], [(15, 9), (15, 9.4)]],
    "camera": [[(3, 20), (1.8, 19), (1.8, 8), (3, 7), (7, 7), (9, 4), (15, 4), (17, 7), (21, 7), (22.2, 8), (22.2, 19), (21, 20), (3, 20)],
               _arc(12, 13, 4, 0, 360)],
    "mic": [_arc(12, 4.5, 3, 180, 360) + _arc(12, 11.5, 3, 0, 180) + [(9, 4.5)], [(5, 10.5)] + _arc(12, 11.5, 7, 180, 0) + [(19, 10.5)],
            [(12, 18.5), (12, 22)], [(8, 22), (16, 22)]],
}


def icon_png(name, size, colour):
    """One of the icons as a see-through PNG."""
    rgb = bytes(int(colour[i:i + 2], 16) for i in (1, 3, 5))
    lines = [(a, b) for part in ICONS[name] for a, b in zip(part, part[1:])]
    rows, unit = [], 24 / size
    for py in range(size):
        row = bytearray(b"\0")
        for px in range(size):
            x, y, best = (px + 0.5) * unit, (py + 0.5) * unit, 99.0
            for (ax, ay), (bx, by) in lines:
                dx, dy = bx - ax, by - ay
                k = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy or 1)))
                best = min(best, (x - ax - k * dx) ** 2 + (y - ay - k * dy) ** 2)
            row += rgb + bytes([round(255 * max(0.0, min(1.0, (1.05 - math.sqrt(best)) / unit + 0.5)))])
        rows.append(bytes(row))
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(b"".join(rows))) + chunk(b"IEND", b""))


class Traffic:
    """Counts what goes in and out of this computer, and keeps it under the host's limits."""
    KINDS = {"live": "Lives and calls", "file": "Files", "chat": "Chat and games"}

    def __init__(self):
        self.lock = threading.Lock()
        self.total = collections.Counter()          # (kind, out?) -> bytes
        self.limits = {"live": 0, "file": 0}        # bytes a second, 0 means no limit
        self.saved, self.saved_at, self.free_at = 0.0, time.monotonic(), {True: 0.0, False: 0.0}
        self.last = (time.monotonic(), collections.Counter(), collections.Counter())

    def count(self, kind, out, n, lid=None):
        with self.lock:
            self.total[kind, out] += n
            if lid is not None:
                self.total[lid, out] += n           # and for this one live or call

    def fits(self, n):
        """Whether one more picture of this size may be sent out now. If not, it is left out."""
        limit = self.limits["live"]
        if not limit:
            return True
        with self.lock:
            now = time.monotonic()
            self.saved = min(limit / 2, self.saved + (now - self.saved_at) * limit)
            self.saved_at = now
            if self.saved < n:
                return False
            self.saved -= n
            return True

    def pace(self, out, n):
        """Count a piece of a file, and wait when files go faster than the limit."""
        self.count("file", out, n)
        limit = self.limits["file"]
        if limit:
            with self.lock:
                self.free_at[out] = max(time.monotonic(), self.free_at[out]) + n / limit
                wait = self.free_at[out] - time.monotonic()
            time.sleep(min(2, wait))

    def speeds(self):
        """Bytes a second since about a second ago."""
        with self.lock:
            at, before, speed = self.last
            now = time.monotonic()
            if now - at > 0.6:
                speed = collections.Counter({k: (v - before[k]) / (now - at) for k, v in self.total.items()})
                self.last = (now, self.total.copy(), speed)
            return speed


TRAFFIC = Traffic()


class ClientLink:
    """The server's side of one member's connection.

    Everything sent is queued and written by a background thread, so one slow or
    frozen computer can never freeze the room for everybody else.
    """
    MAX_PENDING = 24 * 1024 * 1024

    def __init__(self, sock):
        self._sock = sock
        self._queue = collections.deque()
        self._pending = 0
        self._cond = threading.Condition()
        self._closing = False
        self._dead = False
        self.expelled = False      # kicked or banned
        self.superseded = False    # the same person reconnected
        self.local = False         # on this same computer, so nothing goes over the network
        self.last_seen = time.time()
        self._thread = threading.Thread(target=self._writer, daemon=True)
        self._thread.start()

    def sendall(self, data):
        with self._cond:
            if self._closing or self._dead:
                raise OSError("Connection is closed")
            overloaded = self._pending + len(data) > self.MAX_PENDING
            if not overloaded:
                self._queue.append(bytes(data))
                self._pending += len(data)
                self._cond.notify()
        if overloaded:
            self._kill()
            raise OSError("Member is too slow to keep up")

    def _writer(self):
        try:
            while True:
                with self._cond:
                    while not self._queue and not self._closing and not self._dead:
                        self._cond.wait()
                    if self._dead or not self._queue:
                        break
                    data = self._queue.popleft()
                    self._pending -= len(data)
                self._sock.sendall(data)
                if not self.local:
                    TRAFFIC.count("chat", True, len(data))
            if not self._dead:
                # Let the last message (such as "you were kicked") arrive before closing.
                self._sock.shutdown(socket.SHUT_WR)
                time.sleep(0.3)
        except OSError:
            pass
        self._kill()

    def _kill(self):
        with self._cond:
            self._dead = True
            self._cond.notify_all()
        try:
            self._sock.shutdown(socket.SHUT_RDWR)   # wakes a thread that is still reading
        except OSError:
            pass
        try:
            self._sock.close()
        except OSError:
            pass

    def close(self):
        """Send what is still queued, then close."""
        with self._cond:
            if self._closing:
                return
            self._closing = True
            self._cond.notify_all()
        t = threading.Timer(5.0, self._kill)
        t.daemon = True
        t.start()

    def wait_closed(self, timeout):
        self._thread.join(max(0, timeout))

    def recv(self, n):
        return self._sock.recv(n)

    def makefile(self, *args, **kwargs):
        return self._sock.makefile(*args, **kwargs)

    def settimeout(self, value):
        self._sock.settimeout(value)


MEDIA_HEAD = struct.Struct(">II")      # in front of each piece of sound or video: how many bytes, and whose it is
MAX_MEDIA = 250_000
CALL_SECONDS = 40                      # how long a call rings


def small_buffer(sock):
    """Let little sound and video wait inside the system, so it is never old when it arrives."""
    try:
        getattr(sock, "_raw", sock).setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 131072)
    except OSError:
        pass


def hang_up(sock):
    """Close a connection that another thread may be reading from."""
    try:
        getattr(sock, "_raw", sock).shutdown(socket.SHUT_RDWR)
    except OSError:
        pass
    try:
        sock.close()
    except OSError:
        pass


def read_media(sock, lid=None):
    """(whose, data), the next piece of sound or video."""
    size, uid = MEDIA_HEAD.unpack(_recv_exact(sock, MEDIA_HEAD.size))
    if not 0 < size <= MAX_MEDIA:
        raise ValueError("bad size")
    TRAFFIC.count("live", False, size, lid)
    return uid, _recv_exact(sock, size)


class MediaLink:
    """One person's line to the bridge, for sound or for video. Nothing old waits here: of the video only the
    newest picture of each person, of the sound less than a second."""

    def __init__(self, sock, kind, lid):
        self.lid = lid
        self.sock, self.kind, self.waiting, self.closed = sock, kind, collections.OrderedDict(), False
        self.cond, self.count = threading.Condition(), 0
        small_buffer(sock)
        threading.Thread(target=self._writer, daemon=True).start()

    def put(self, uid, data):
        with self.cond:
            self.count += 1
            self.waiting[uid if self.kind == "v" else (uid, self.count)] = (uid, data)      # somebody who waits already keeps their place
            if len(self.waiting) > 100:
                self.waiting.popitem(last=False)
            self.cond.notify()

    def _writer(self):
        try:
            self.sock.sendall(b"OK\n")
            while True:
                with self.cond:
                    while not self.waiting and not self.closed:
                        self.cond.wait()
                    if self.closed:
                        return
                    uid, data = self.waiting.popitem(last=False)[1]
                if self.kind == "v" and not TRAFFIC.fits(len(data)):
                    continue                 # over the host's limit: this picture is skipped
                self.sock.sendall(MEDIA_HEAD.pack(len(data), uid) + data)
                TRAFFIC.count("live", True, len(data), self.lid)
        except OSError:
            self.close()

    def close(self):
        with self.cond:
            self.closed = True
            self.cond.notify()
        hang_up(self.sock)


class MediaHub:
    """The bridge: passes sound and video on between the people in a live or call that runs through this computer.
    The room says who may come in, and who may talk or show their camera."""

    def __init__(self):
        self.lock = threading.Lock()
        self.reported = None        # what the room last heard about the traffic here
        self.rooms = {}             # live -> {"epoch", "keys", "talk", "cams", "links": {(uid, kind): MediaLink}}
        self.here = None            # (live, my uid, what to call with (kind, uid, data)) when I am in one of them myself

    def update(self, found):
        gone = []
        with self.lock:
            old, self.rooms = self.rooms, {}
            for d in found:
                was = old.pop(d["id"], None)
                if was and was["epoch"] != d["epoch"]:
                    gone += was["links"].values()
                    was = None
                room = self.rooms[d["id"]] = {"epoch": d["epoch"], "report": d.get("report"), "keys": dict(d["keys"]), "talk": set(d["talk"]), "cams": set(d["cams"]),
                                              "links": was["links"] if was else {}}
                for who in [w for w in room["links"] if w[0] not in room["keys"].values()]:
                    gone.append(room["links"].pop(who))
            for room in old.values():
                gone += room["links"].values()
        for link in gone:
            link.close()

    def report(self):
        """The traffic of each live that runs through here, when it changed and the host's version wants to know."""
        speed = TRAFFIC.speeds()
        with self.lock:
            found = {lid: (r["epoch"], int(speed[lid, False]), int(speed[lid, True])) for lid, r in self.rooms.items() if r["report"]}
        if found == self.reported:
            return None
        self.reported = found
        return {lid: load[1:] for lid, load in found.items()} or None

    def serve(self, sock, kind, key):
        """One connection, until it ends. The room's message about a newcomer can be a moment behind them."""
        for _ in range(60):
            with self.lock:
                lid, uid = next(((i, r["keys"][key]) for i, r in self.rooms.items() if key in r["keys"]), (None, None))
                if lid is not None:
                    links = self.rooms[lid]["links"]
                    old = links.get((uid, kind))
                    link = links[uid, kind] = MediaLink(sock, kind, lid)
                    break
            time.sleep(0.05)
        else:
            sock.sendall(b"NO\n")
            return
        if old:
            old.close()
        try:
            while not link.closed:
                self.pass_on(lid, uid, kind, read_media(sock, lid)[1])
        except (OSError, ValueError):
            pass
        finally:
            link.close()
            with self.lock:
                if links.get((uid, kind)) is link:
                    del links[uid, kind]

    def pass_on(self, lid, uid, kind, data):
        with self.lock:
            room = self.rooms.get(lid)
            if not room or uid not in room["talk" if kind == "a" else "cams"]:
                return
            links = [link for (u, k), link in room["links"].items() if k == kind and u != uid]
            here = self.here
        for link in links:
            link.put(uid, data)
        if here and here[0] == lid and here[1] != uid:
            here[2](kind, uid, data)


class HubEnd:
    """My own end when the live or call runs through this very computer."""

    def __init__(self, hub, lid, uid, got):
        self.hub, self.lid, self.uid, self.ready = hub, lid, uid, {"a", "v"}
        hub.here = (lid, uid, got)

    def send(self, kind, data):
        self.hub.pass_on(self.lid, self.uid, kind, data)

    def stop(self):
        if self.hub.here and self.hub.here[:2] == (self.lid, self.uid):
            self.hub.here = None


class MediaEnd:
    """My end when it runs through somebody else's computer: one connection for the sound and another one for the video,
    so that pictures can never hold up the sound."""

    def __init__(self, way, got, failed):
        self.way, self.got, self.failed = way, got, failed
        self.socks, self.ready = {}, set()
        self.stopping = threading.Event()
        for kind in "av":
            threading.Thread(target=self._run, args=(kind,), daemon=True).start()

    def _connect(self, kind):
        raw = socket.create_connection((self.way["ip"], self.way["port"]), timeout=5)
        try:
            raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            # In an encrypted room this is encrypted too, and only with the computer the room told us about
            sock = raw if self.way["fp"] == NO_FINGERPRINT else secure_client_handshake(raw, expected_fp=self.way["fp"])
            sock.sendall(f"MEDIA:{kind}:{self.way['key']}\n".encode("ascii"))
            if _recv_exact(sock, 3) != b"OK\n":
                raise OSError("the key was not accepted")
            sock.settimeout(None)
        except Exception:
            raw.close()
            raise
        small_buffer(sock)
        return sock

    def _run(self, kind):
        misses = 0
        while not self.stopping.is_set():
            try:
                sock = self._connect(kind)
            except Exception:
                misses += 1
                if misses == 2 and not self.stopping.is_set():
                    self.failed(self.way["epoch"])
                self.stopping.wait(1 if misses < 2 else 5)
                continue
            misses = 0
            self.socks[kind] = sock
            self.ready.add(kind)
            if self.stopping.is_set():
                hang_up(sock)
            try:
                while True:
                    uid, data = read_media(sock)
                    self.got(kind, uid, data)
            except (OSError, ValueError):
                pass
            self.ready.discard(kind)
            self.socks.pop(kind, None)
            hang_up(sock)
            self.stopping.wait(0.5)

    def send(self, kind, data):
        sock = self.socks.get(kind)
        if sock:
            try:
                if kind == "v" and not TRAFFIC.fits(len(data)):
                    return
                sock.sendall(MEDIA_HEAD.pack(len(data), 0) + data)
                TRAFFIC.count("live", True, len(data))
            except OSError:
                hang_up(sock)               # the reading side connects again

    def stop(self):
        self.stopping.set()
        for sock in list(self.socks.values()):
            hang_up(sock)


def get_lan_ip():
    """Returns the primary LAN IP address of the local machine."""
    for target in ("8.8.8.8", "1.1.1.1"):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect((target, 80))
            ip = s.getsockname()[0]
            s.close()
            if ip and not ip.startswith("127."):
                return ip
        except Exception:
            pass
    try:
        ip = socket.gethostbyname(socket.gethostname())
        if ip and not ip.startswith("127."):
            return ip
    except Exception:
        pass
    return "127.0.0.1"


def get_broadcast_targets():
    """Every broadcast address worth trying."""
    targets = ["255.255.255.255"]
    try:
        out = subprocess.run(["ip", "-4", "-o", "addr", "show"], capture_output=True,
                             text=True, timeout=2).stdout
        for m in re.finditer(r"inet (\d+\.\d+\.\d+\.\d+)/\d+.*?brd (\d+\.\d+\.\d+\.\d+)", out):
            if not m.group(1).startswith("127."):
                targets.append(m.group(2))
    except Exception:
        pass
    lan = get_lan_ip()
    if not lan.startswith("127."):
        a, b, c, _ = lan.split(".")
        targets.append(f"{a}.{b}.{c}.255")
    seen, unique = set(), []
    for t in targets:
        if t not in seen:
            seen.add(t)
            unique.append(t)
    return unique


def get_next_available_port():
    """Dynamically yields ports, expanding the pool ceiling if all current ones are busy."""
    global _dynamic_port_ceiling
    while True:
        for p in range(PORT_POOL_START, _dynamic_port_ceiling + 1):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            if os.name == "nt":
                # On Windows, SO_REUSEADDR lets a second program share a port that is already
                # in use, so a new room could silently end up on an old room's port.
                if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
                    sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            else:
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("0.0.0.0", p))
                return sock, p
            except OSError:
                sock.close()
                continue
        _dynamic_port_ceiling += 1
        print(f"[Server] Pool exhausted! Dynamically expanding port ceiling to {_dynamic_port_ceiling}...")


def _room_from_info(info, host):
    """Build a room-list entry from a discovery reply (None if it isn't one)."""
    room = info.get("room")
    port = info.get("port")
    if not room or not port:
        return None
    version = info.get("version", "Unknown")
    # V2.3.0 rooms were always encrypted and didn't advertise it.
    encrypted = bool(info["encrypted"]) if "encrypted" in info else (version == "V2.3.0")
    return {
        "host": host,
        "port": port,
        "room": room,
        "version": version,
        "has_password": bool(info.get("has_password", False)),
        "is_verified": bool(info.get("is_verified", False)),
        "join_muted": bool(info.get("join_muted", False)),
        "domain_restriction": info.get("domain_restriction", ""),
        "encrypted": encrypted,
        "users": int(info.get("users") or 0),
        "max_users": int(info.get("max_users") or 0),
    }


def discover_rooms(timeout=2.5):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    sock.settimeout(0.3)

    lan = get_lan_ip()
    if not lan.startswith("127."):
        try:
            sock.bind((lan, 0))
        except OSError:
            pass

    targets = get_broadcast_targets()

    def send_probe():
        sent = False
        for t in targets:
            try:
                sock.sendto(b"CHATROOM_DISCOVER_V1", (t, DISCOVERY_PORT))
                sent = True
            except OSError:
                continue
        return sent

    if not send_probe():
        sock.close()
        return []

    results = {}
    start_time = time.time()
    end_time = start_time + timeout
    resent = False
    while time.time() < end_time:
        if not resent and time.time() - start_time > timeout / 2:
            send_probe()
            resent = True
        try:
            data, addr = sock.recvfrom(1024)
        except socket.timeout:
            continue
        except OSError:
            break
        try:
            entry = _room_from_info(json.loads(data.decode("utf-8")), addr[0])
        except (ValueError, TypeError, AttributeError):
            continue
        if entry is None:
            continue
        results[(addr[0], entry["port"])] = entry
    sock.close()
    return list(results.values())


def discover_direct(ip, timeout=2.0):
    try:
        ip = str(ipaddress.ip_address(ip.strip()))
    except ValueError:
        return None
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(0.5)
    found = []
    try:
        end_time = time.time() + timeout
        sock.sendto(b"CHATROOM_DISCOVER_V1", (ip, DISCOVERY_PORT))
        while time.time() < end_time and not found:
            try:
                data, addr = sock.recvfrom(1024)
            except socket.timeout:
                continue
            try:
                entry = _room_from_info(json.loads(data.decode("utf-8")), addr[0])
            except (ValueError, TypeError, AttributeError):
                continue
            if entry is not None:
                found.append(entry)
    except OSError:
        pass
    finally:
        sock.close()
    return found


def send_verification_email(sender_email, app_password, recipient_email, code, subject_prefix="LAN-Link"):
    msg = EmailMessage()
    msg["Subject"] = f"{subject_prefix} Verification Code"
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg.set_content(
        f"Your LAN-Link 2-Step verification code is:\n\n{code}\n\n"
        "This code expires shortly. Do not share it with anyone."
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)


class RoomServer:
    def __init__(self, room_name, password, is_verified=False, domain_restriction="", smtp_sender="", smtp_password="", encrypted=False):
        if encrypted and not HAS_CRYPTO:
            raise RuntimeError("The 'cryptography' module is required to host an encrypted room")
        self.encrypted = bool(encrypted)
        self.room_name = room_name
        self.password = password
        self.is_verified = is_verified
        self.domain_restriction = domain_restriction.strip().lower()
        self.smtp_sender = smtp_sender.strip()
        self.smtp_password = smtp_password.strip()

        self.socket = None
        self.discovery_socket = None
        self.port = None
        self.clients = {}
        self.host_socket = None
        self.is_locked = False
        self.join_muted = False
        self.op_password = "no"
        self.banned_records = []
        self.board_on = True
        self.marks = []            # warnings and whiteboard bans of people who left, for when they come back

        self.motd = ""             # extra line in the welcome message
        self.max_users = 0         # 0 = no limit
        self.history_size = 50     # earlier messages shown to people who join
        self.slowmode = 0          # seconds between messages for members
        self.word_filter = set()
        self.pinned = None
        self.rights = {r: default for r, (default, _, _) in RIGHTS.items()}     # feature -> who may use it
        self.messages = collections.OrderedDict()   # id -> message
        self.next_message_id = 1
        self.next_uid = 1
        self.sessions = {}         # reconnect token -> what to restore
        self.failed_logins = {}    # ip -> times of recent wrong passwords
        self.strokes = collections.deque()          # whiteboard: (points, line)
        self.stroke_points = 0
        self.board_texts = {}      # id -> what is written on the whiteboard
        self.lives = {}            # every live and call that is on. Nobody can be in two at once
        self.live_count = 0
        self.live_mode = "normal"  # one of LIVE_MODES
        self.helps = True          # this computer may carry other people's lives and calls when theirs can't
        self.games = {}
        self.next_game_id = 1
        self.todos = []
        self.next_todo_id = 1
        self.timer = None
        self.voices = collections.OrderedDict()      # message id -> recording
        self.photos = collections.OrderedDict()      # message id -> JPEG
        self.tables = {}           # games with their own window
        self.groups = {}           # group chats inside this room
        self.group_of = {}         # message id -> the group chat it belongs to
        self.next_group_id = 1
        self.sketch = None         # the running draw and guess game
        self.save_path = None      # where the room's rules are remembered, if the host wants that
        self.saved_text = ""
        self.last_saved = time.time()
        self.started_at = time.time()
        self._stopped = threading.Event()

        self.shared_files = {}
        self.next_file_id = 1

        self.lock = threading.RLock()
        self.running = False

        if HAS_CRYPTO:
            self.identity = load_or_create_identity()
            self.fingerprint = fingerprint_of(_public_raw(self.identity.public_key()))
        else:
            self.identity = None
            self.fingerprint = ""

    def start(self):
        sock, port = get_next_available_port()
        if sock is None or port is None:
            return None

        try:
            sock.listen()
            sock.settimeout(0.5)   # so the accept loop notices when the room is closed
            self.socket = sock
            self.port = port
        except OSError:
            sock.close()
            return None

        self.running = True
        self._accept_thread = threading.Thread(target=self._accept_loop, daemon=True)
        self._accept_thread.start()
        threading.Thread(target=self._discovery_responder, daemon=True).start()
        threading.Thread(target=self._ticker, daemon=True).start()
        return self.port

    def stop(self):
        with self.lock:
            first = self.running
            self.running = False
        if not first:
            # Another thread is already closing the room: just wait for it.
            self._stopped.wait(2.0)
            return
        if self.save_path:
            self._save_room()
        with self.lock:
            links = list(self.clients.keys())
            for link in links:
                try:
                    link.sendall(b"KICKED:Host closed the room\n")
                except OSError:
                    pass
                link.close()
            self.clients.clear()
        if self.socket:
            # Wait for the accept loop to finish: closing a listening socket while another
            # thread is still inside accept() leaves the port open and the old room answering.
            t = getattr(self, "_accept_thread", None)
            if t and t is not threading.current_thread():
                t.join(timeout=2.0)
            try:
                self.socket.close()
            except OSError:
                pass
            self.socket = None
        deadline = time.time() + 1.0
        for link in links:
            link.wait_closed(deadline - time.time())
        self._stopped.set()

    def _ticker(self):
        """Keeps everyone's member list fresh and drops connections that went silent."""
        last = None
        while self.running:
            time.sleep(0.4)
            with self.lock:
                now = time.time()
                for link in list(self.clients):
                    if now - link.last_seen > DEAD_AFTER_SECONDS:
                        link._kill()
                self._tick_extras()
                line = self._users_line()
                if line != last and self.clients:
                    last = line
                    self._broadcast(line)
                self._send_live()
                self._send_warns()

    def _send_warns(self):
        """How often each person was warned. Only for the people who can warn."""
        with self.lock:
            line = "WARNS:" + json.dumps({c["uid"]: c["warns"] for c in self.clients.values() if c["warns"]})
            for sock, c in list(self.clients.items()):
                mine = line if self._can(sock, "moderate") else "WARNS:{}"
                if mine != c.get("warns_sent", "WARNS:{}"):
                    c["warns_sent"] = mine
                    self._tell_quietly(sock, mine)

    def _send_files(self, sock):
        """Every file this person can download, also those from before they joined."""
        with self.lock:
            out = []
            for fid, f in self.shared_files.items():
                if self._may_see(sock, f["mid"]):
                    g = self.groups.get(self.group_of.get(f["mid"]))
                    out.append({"fid": fid, "name": f["filename"], "size": f["filesize"], "by": f["owner_name"],
                                "mine": f["owner_sock"] is sock, "group": g["name"] if g else ""})
            self._tell_quietly(sock, "FILES:" + json.dumps(out[::-1]))

    def _tell_moderators(self, text):
        for sock in list(self.clients):
            if self._can(sock, "moderate"):
                self._tell_quietly(sock, f"SYS_ALERT:** {text} **")

    def _handle_warning(self, sock, cmd, arg):
        name, _, rest = arg.partition(" ")
        rest = " ".join(rest.split())[:300]
        other_sock, other = self._find_user(name)
        if not other or cmd == "/warn" and not rest or cmd == "/unwarn" and rest.lower() not in ("", "all"):
            self._tell(sock, "Usage: /warn <user> <reason>" if cmd == "/warn" else "Usage: /unwarn <user> [all]")
            return
        if other["is_host"] or other_sock is sock:
            self._tell(sock, "Error: You can't change your own warnings." if other_sock is sock else "Error: The host can't be warned.")
            return
        me = self.clients[sock]["username"]
        with self.lock:
            if cmd == "/warn":
                other["warns"] += 1
                self._tell_quietly(other_sock, "WARNING:" + json.dumps({"by": me, "why": rest}))
                text = f"{me} warned {other['username']}: {rest}"
            elif not other["warns"]:
                self._tell(sock, f"Error: {other['username']} has no warnings.")
                return
            else:
                other["warns"] = 0 if rest else other["warns"] - 1
                text = f"{me} took away {'all warnings' if rest else 'a warning'} from {other['username']}"
            n = other["warns"]
            self._tell_moderators(f"{text} ({n} warning{'' if n == 1 else 's'})")

    def _handle_whiteboard(self, sock, arg):
        do, _, name = arg.partition(" ")
        do, me = do.lower(), self.clients[sock]["username"]
        if do in ("on", "off"):
            with self.lock:
                if self.board_on != (do == "on"):
                    self.board_on = do == "on"
                    if self.sketch and not self.board_on:
                        self._stop_sketch("the whiteboard was turned off")
                    self._broadcast(f"SYS_ALERT:** {me} turned the whiteboard {do} **\n")
                    self._broadcast(self._users_line())
            return
        other_sock, other = self._find_user(name)
        if do not in ("ban", "unban") or not other:
            self._tell(sock, "Usage: /whiteboard <on | off>, or /whiteboard <ban | unban> <user>")
        elif other["is_host"]:
            self._tell(sock, "Error: The host can't be banned from the whiteboard.")
        else:
            with self.lock:
                if do == "ban":
                    other["rights"]["board"] = False
                else:
                    other["rights"].pop("board", None)
                self._tell_quietly(other_sock, f"SYS_ALERT:** You can {'no longer' if do == 'ban' else 'now'} use the whiteboard **")
                self._tell_moderators(f"{me} {'banned' if do == 'ban' else 'unbanned'} {other['username']} {'from' if do == 'ban' else 'on'} the whiteboard")
                self._broadcast(self._users_line())

    def _users_line(self):
        with self.lock:
            users = [{
                "uid": c["uid"], "name": c["username"], "host": c["is_host"], "op": c["is_op"],
                "muted": c["is_muted"], "afk": bool(c.get("is_afk")), "ver": "@" in c["email"],
                "status": c.get("status", ""), "col": c.get("colour", ""),
                "can": [r for r in RIGHTS if self._can(s, r)], "own": c["rights"],
            } for s, c in self.clients.items()]
        users.sort(key=lambda u: (not u["host"], not u["op"], u["name"].lower()))
        return "USERS:" + json.dumps(users) + "\n"

    def _discovery_responder(self):
        udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        udp_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            udp_sock.bind(("0.0.0.0", DISCOVERY_PORT))
        except OSError:
            return
        self.discovery_socket = udp_sock
        udp_sock.settimeout(1.0)

        while self.running:
            try:
                data, addr = udp_sock.recvfrom(1024)
            except socket.timeout:
                continue
            except OSError:
                break
            if data == b"CHATROOM_DISCOVER_V1":
                reply = json.dumps({
                    "room": self.room_name,
                    "port": self.port,
                    "version": PROTOCOL,
                    "has_password": bool(self.password),
                    "is_verified": self.is_verified,
                    "join_muted": self.join_muted,
                    "domain_restriction": self.domain_restriction,
                    "encrypted": self.encrypted,
                    "users": len(self.clients),
                    "max_users": self.max_users
                }).encode("utf-8")
                try:
                    udp_sock.sendto(reply, addr)
                except OSError:
                    pass
        udp_sock.close()

    def _accept_loop(self):
        listener = self.socket
        while self.running:
            try:
                sock, addr = listener.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            if not self.running:
                sock.close()
                break
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)      # no waiting, pong needs that
            threading.Thread(target=self._handle_client, args=(sock, addr), daemon=True).start()

    def _broadcast(self, message, exclude=None):
        if message.startswith("SYS_ALERT:"):
            message = "SYS_ROOM:" + message[10:]        # routine news, which people can switch off
        with self.lock:
            dead = []
            for sock in self.clients:
                if sock is exclude:
                    continue
                try:
                    sock.sendall(message.encode("utf-8") if isinstance(message, str) else message)
                except OSError:
                    dead.append(sock)
            for sock in dead:
                self._cleanup_disconnected_client_locked(sock)

    def _cleanup_disconnected_client_locked(self, sock):
        info = self.clients.pop(sock, None)
        if info is None:
            return
        if self.host_socket is sock:
            self.host_socket = None
        if info["warns"] or info["rights"].get("board") is False:
            self.marks = self.marks[-199:] + [{"uid": info["uid"], "name": info["username"].lower(), "ip": info["ip"], "warns": info["warns"],
                                               "board": info["rights"].get("board")}]
        if not sock.expelled:
            # Lets someone whose Wi-Fi dropped come back as the same person, still muted or operator.
            self.sessions[info["token"]] = {k: info[k] for k in ("uid", "is_op", "is_muted", "status", "colour", "rights")}
            while len(self.sessions) > 200:
                self.sessions.pop(next(iter(self.sessions)))
        for fid in [f for f, i in self.shared_files.items() if i["owner_sock"] is sock]:
            self._remove_file_locked(fid, "owner disconnected")
        self._leave_live(info["uid"])
        for g in list(self.games.values()):
            if info["uid"] in (g["x"], g["o"]):
                self._end_game_locked(g, "left")
        if sock.expelled:
            for g in list(self.groups.values()):
                if info["uid"] in g["members"] | g["invited"]:
                    self._leave_group(g, info["uid"], info["username"])

    def _remove_file_locked(self, fid, reason):
        removed = self.shared_files.pop(fid, None)
        if not removed:
            return
        g = self.groups.get(self.group_of.get(removed["mid"]))
        if removed["mid"] in self.group_of:      # shared in a group chat, so only its members hear about it
            for m in g["log"] if g else ():
                if m["id"] == removed["mid"]:
                    m["file"]["gone"] = True
                    self._send_to_group(g, "GROUP_UPD:" + json.dumps({"gid": g["id"], "m": self._public_message(m)}))
            return
        m = self.messages.get(removed.get("mid"))
        if m:
            m["file"]["gone"] = True
            self._send_update(m)
        self._broadcast(f"SYS_ALERT:** File '{removed['filename']}' (ID {fid}) removed because {reason} **\n")

    # ------------------------------------------------------------------
    #  Messages with ids (replies, edits, reactions, polls, files)
    # ------------------------------------------------------------------
    @staticmethod
    def _public_message(m):
        out = {k: m[k] for k in ("id", "uid", "user", "op", "ver", "time", "text", "kind", "reply", "edited", "all", "col")}
        out["re"] = {e: list(who.values()) for e, who in m["re"].items() if who}
        if m.get("file"):
            out["file"] = m["file"]
        for extra in ("voice", "table", "photo"):
            if m.get(extra):
                out[extra] = m[extra]
        if m.get("poll"):
            p = m["poll"]
            counts = [0] * len(p["opts"])
            for choice in p["votes"].values():
                counts[choice] += 1
            out["poll"] = {"opts": p["opts"], "counts": counts, "closed": p["closed"]}
        return out

    def _send_update(self, m):
        self._broadcast("MSG_UPD:" + json.dumps(self._public_message(m)) + "\n")

    def _post(self, sock, text, kind="chat", reply=None, group=None, **extra):
        """Give a message an id, remember it and send it to everyone."""
        with self.lock:
            c = self.clients[sock]
            m = {
                "id": self.next_message_id, "uid": c["uid"], "user": c["username"],
                "op": self._is_admin(sock), "ver": "@" in c["email"], "col": c["colour"], "time": time.strftime("%H:%M:%S"),
                "text": self._censor(text), "kind": kind, "reply": reply, "edited": False, "re": {},
                "all": bool(self._is_admin(sock) and re.search(r"@everyone\b", text, re.IGNORECASE)),
            }
            m.update(extra)
            self.next_message_id += 1
            if group is not None:
                self.group_of[m["id"]] = group["id"]
                group["log"].append(m)
                self._send_to_group(group, "GROUP_MSG:" + json.dumps({"gid": group["id"], "m": self._public_message(m)}))
                return m
            self.messages[m["id"]] = m
            while len(self.messages) > MAX_STORED_MESSAGES:
                self.messages.popitem(last=False)
            self._broadcast("MSG:" + json.dumps(self._public_message(m)) + "\n")
            return m

    def _censor(self, text):
        for word in self.word_filter:
            text = re.sub(r"(?<!\w)" + re.escape(word) + r"(?!\w)", "*" * len(word), text, flags=re.IGNORECASE)
        return text

    def _find_message(self, sock, ref):
        """Find a message by id (or 'last'). Tells the user and returns None if there isn't one."""
        ref = ref.strip().lstrip("#").lower()
        m = None
        with self.lock:
            if ref == "last" and self.messages:
                m = self.messages[next(reversed(self.messages))]
            elif ref.isdecimal():
                m = self.messages.get(int(ref))
        if m is None:
            self._tell(sock, "Error: That message was not found (it may be too old). Right-click a message to see its number.")
        return m

    def _find_user(self, query):
        """(socket, info) for an exact or partial username, preferring an exact match."""
        q = query.strip().lstrip("@").lower()
        if not q:
            return None, None
        with self.lock:
            for s, c in self.clients.items():
                if c["username"].lower() == q:
                    return s, c
            for s, c in self.clients.items():
                if c["username"].lower().startswith(q):
                    return s, c
        return None, None

    @staticmethod
    def _tell(sock, line):
        sock.sendall((line + "\n").encode("utf-8"))

    def _may_talk(self, sock):
        """Flood protection for everyone, slow mode for members."""
        c = self.clients[sock]
        now = time.time()
        recent = [t for t in c["sent_times"] if now - t < 5]
        if len(recent) >= 10:
            self._tell(sock, "Error: You are sending messages too fast. Wait a few seconds.")
            return False
        if self.slowmode and not self._is_admin(sock):
            wait = c["last_post"] + self.slowmode - now
            if wait > 0:
                self._tell(sock, f"Error: Slow mode is on. You can post again in {int(wait) + 1} second(s).")
                return False
        recent.append(now)
        c["sent_times"] = recent
        c["last_post"] = now
        return True

    def _handle_say(self, sock, payload):
        """A chat message typed in the box, possibly a reply or an edit."""
        try:
            data = json.loads(payload)
            text = str(data.get("text", ""))
        except (ValueError, AttributeError):
            return
        text = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", "", text).strip()[:MAX_MESSAGE_LEN]
        if not text:
            return
        if self._sketch_guess(sock, text):
            return
        if data.get("edit") is not None:
            m = self._find_message(sock, str(data["edit"]))
            if m is None:
                return
            if m["uid"] != self.clients[sock]["uid"] or m["kind"] not in ("chat", "me"):
                self._tell(sock, "Error: You can only edit your own text messages.")
                return
            with self.lock:
                m["text"] = self._censor(text)
                m["edited"] = True
                self._send_update(m)
            return
        reply = None
        if data.get("reply") is not None:
            r = self._find_message(sock, str(data["reply"]))
            if r is None:
                return
            reply = {"id": r["id"], "user": r["user"], "text": " ".join((r["text"] or message_label(r)).split())[:80]}
        if self._may_talk(sock):
            self._post(sock, text, reply=reply)

    def _handle_share(self, sock, payload, client_ip):
        try:
            data = json.loads(payload)
            owner_fp, size, port = str(data["fp"]), int(data["size"]), int(data["port"])
            nonce, name, thumb = str(data["nonce"])[:64], safe_filename(data["name"]), data.get("thumb")
        except (ValueError, KeyError, TypeError):
            return
        if not re.fullmatch(r"[0-9a-f]{64}", owner_fp) or size < 0 or not 0 < port < 65536:
            return
        if len(self.shared_files) >= 200:
            self._tell(sock, "Error: This room already has 200 shared files. Remove one with /unshare first.")
            return
        ok, group = self._group_for(sock, data)
        if not ok:
            return
        owner_ip = get_lan_ip() if client_ip.startswith("127.") or client_ip == "::1" else client_ip
        with self.lock:
            fid = self.next_file_id
            self.next_file_id += 1
            self._tell(sock, "FILE_REGISTERED:" + json.dumps({"fid": fid, "nonce": nonce}))
            m = self._post(sock, "", kind="file", group=group, file={
                "fid": fid, "name": name, "size": size, "gone": False,
                "thumb": thumb if valid_thumbnail(thumb) else ""})
            self.shared_files[fid] = {
                "owner_sock": sock, "owner_name": self.clients[sock]["username"], "owner_ip": owner_ip,
                "file_port": port, "filename": name, "filesize": size, "fingerprint": owner_fp, "mid": m["id"],
            }

    def _handle_board_text(self, sock, payload):
        """Something written on the whiteboard: new, changed, or removed when it has no words."""
        if self.sketch:
            self._tell(sock, "Error: Nobody can write on the whiteboard during draw and guess.")
            return
        try:
            d = json.loads(payload)
            d = {"id": str(d["id"]), "x": min(1000, max(0, int(d["x"]))), "y": min(1000, max(0, int(d["y"]))),
                 "s": min(80, max(8, int(d["s"]))), "c": str(d["c"]), "text": str(d["text"])[:500].rstrip()}
        except (ValueError, KeyError, TypeError, OverflowError):
            return
        if not re.fullmatch(r"[0-9a-f]{4,16}", d["id"]) or not re.fullmatch(r"#[0-9a-fA-F]{6}", d["c"]):
            return
        with self.lock:
            if d["text"]:
                if d["id"] not in self.board_texts and len(self.board_texts) >= 200:
                    self._tell(sock, "Error: The whiteboard is full of text. Remove some first.")
                    return
                d["text"] = self._censor(d["text"])
                self.board_texts[d["id"]] = d
            elif not self.board_texts.pop(d["id"], None):
                return
            self._broadcast("BTEXT:" + json.dumps(d) + "\n", exclude=sock)

    def _handle_draw(self, sock, payload):
        """Check one whiteboard stroke, remember it and pass it on."""
        if self.sketch and (self.sketch["phase"] != "draw" or self.clients[sock]["uid"] != self.sketch["drawer"]):
            return      # during draw and guess only the artist draws
        try:
            d = json.loads(payload)
            pts = [[min(1000, max(0, int(x))), min(1000, max(0, int(y)))] for x, y in d["p"][:200]]
            width = min(60, max(1, int(d["w"])))
            colour = str(d["c"])
        except (ValueError, KeyError, TypeError, OverflowError):
            return
        if not pts or not re.fullmatch(r"#[0-9a-fA-F]{6}", colour):
            return
        line = "DRAW:" + json.dumps({"p": pts, "c": colour, "w": width}) + "\n"
        with self.lock:
            self.strokes.append((len(pts), line))
            self.stroke_points += len(pts)
            while self.stroke_points > MAX_BOARD_POINTS:
                self.stroke_points -= self.strokes.popleft()[0]
            self._broadcast(line, exclude=sock)

    # ------------------------------------------------------------------
    #  Tic-tac-toe
    # ------------------------------------------------------------------
    def _sock_of(self, uid):
        for s, c in self.clients.items():
            if c["uid"] == uid:
                return s
        return None

    def _send_game(self, g):
        for mark, uid in (("X", g["x"]), ("O", g["o"])):
            s = self._sock_of(uid)
            if s:
                try:
                    self._tell(s, "TTT:" + json.dumps({
                        "gid": g["id"], "kind": g["kind"], "you": mark, "board": g["board"], "turn": g["turn"],
                        "over": g["over"], "x": g["x_name"], "o": g["o_name"], "late": g.get("late", False),
                        "left": self._game_clock(g)}))
                except OSError:
                    pass

    def _game_clock(self, g):
        """Seconds left for a move in tic-tac-toe or Connect Four, or None without a timer."""
        if not g["clock"] or not g["started"] or g["over"]:
            return None
        if g.get("clock_for") != g["board"]:         # a new turn
            g["clock_for"], g["clock_ends"] = g["board"], time.time() + MOVE_SECONDS
        return max(0, g["clock_ends"] - time.time())

    def _table_clock(self, t):
        """The same for chess and pool."""
        if not t["clock"] or t["state"] != "playing" or t["game"] not in ("chess", "pool"):
            return None
        extra = 0
        if t["game"] == "chess":
            turn = len(t["chess"].history)
        else:
            if t["pool"]["busy"]:
                return None
            turn = t["pool"]["shots"]
            extra = len(t["film"]["pictures"]) / POOL_FILM if t.get("film") else 0       # first everyone watches the shot
        if t.get("clock_for") != turn:
            t["clock_for"], t["clock_ends"] = turn, time.time() + MOVE_SECONDS + extra
        return max(0, t["clock_ends"] - time.time())

    def _game_news(self, t, text):
        """How a game ended: for the group chat it belongs to, or else for everybody."""
        if t.get("gc") is None:
            self._broadcast(f"SYS_ALERT:** {text} **\n")
        elif t["gc"] in self.groups:
            self._group_line(self.groups[t["gc"]], text)

    def _tell_player(self, sock, gc, text):
        """Something about a game for one person. When it is a group chat's game, they see it there."""
        if gc in self.groups:
            self._tell_quietly(sock, "GROUP_MSG:" + json.dumps({"gid": gc, "m": {"id": 0, "kind": "sys", "uid": 0, "user": "", "text": text}}))
        else:
            self._tell(sock, text)

    def _in_game_group(self, t, uid):
        return t.get("gc") is None or t["gc"] in self.groups and uid in self.groups[t["gc"]]["members"]

    def _tick_clocks(self):
        """Whoever takes too long loses."""
        for g in list(self.games.values()):
            if self._game_clock(g) == 0:
                winner, late, name = ("O", "x_name", "o_name") if g["turn"] == "X" else ("X", "o_name", "x_name")
                g["late"] = True
                self._end_game_locked(g, winner)
                self._game_news(g, f"🏆 {g[name]} beat {g[late]} at {GAME_NAMES[g['kind']]} ({g[late]} ran out of time)")
        for t in list(self.tables.values()):
            late = None
            if self._table_clock(t) == 0:
                late = t["players"][t["pool"]["turn"] if t["game"] == "pool" else 0 if t["chess"].white else 1]
                why = "ran out of time"
            elif t["game"] == "pong" and t["clock"] and t["state"] == "playing" and time.time() - min(t["pong"]["moved"]) > MOVE_SECONDS:
                first, second = t["pong"]["moved"]
                late, why = t["players"][0 if first <= second else 1], "did not move for a minute"
            if late is not None:
                self._end_match(t, winner=next(p for p in t["players"] if p != late), why=f"{t['names'][late]} {why}")

    def _end_game_locked(self, g, result):
        self.games.pop(g["id"], None)
        g["over"] = result
        if g.get("mid"):
            g["state"] = "over"
            self._update_table_message(g)
        if g["started"]:
            self._send_game(g)

    def _handle_game(self, sock, cmd, arg):
        me = self.clients[sock]
        with self.lock:
            if cmd in ("/ttt", "/c4"):
                other_sock, other = self._find_user(arg)
                if not other or other_sock is sock:
                    self._tell(sock, f"Usage: {cmd} <another user who is online>")
                    return
                for g in [g for g in self.games.values() if g["x"] == me["uid"] and not g["started"] and g.get("gc") is None]:
                    self.games.pop(g["id"])       # a new invitation replaces the old one
                gid = self.next_game_id
                self.next_game_id += 1
                self.games[gid] = {"id": gid, "x": me["uid"], "o": other["uid"], "x_name": me["username"],
                                   "o_name": other["username"], "board": " " * (9 if cmd == "/ttt" else 42), "turn": "X", "kind": cmd[1:],
                                   "over": None, "started": False, "clock": me["move_timer"]}
                self._tell(other_sock, "INVITE:" + json.dumps({"gid": gid, "from": me["username"], "game": GAME_NAMES[cmd[1:]]}))
                self._tell(sock, f"SYS_ALERT:** {GAME_NAMES[cmd[1:]]} invitation sent to {other['username']} **")
                return
            parts = arg.split()
            g = self.games.get(int(parts[0])) if parts and parts[0].isdecimal() else None
            if g is None:
                self._tell(sock, "Error: That game is over or was cancelled.")
            elif cmd == "/ttt_accept" and me["uid"] == g["o"] and not g["started"]:
                g["started"] = True
                self._send_game(g)
            elif cmd == "/ttt_move" and g["started"] and len(parts) == 2 and parts[1] in tuple("012345678"):
                mark = "X" if me["uid"] == g["x"] else ("O" if me["uid"] == g["o"] else None)
                cell = int(parts[1])
                if mark != g["turn"]:
                    return
                if g["kind"] == "c4":     # the disc falls to the lowest free row of its column
                    free = [r * 7 + cell for r in range(6) if cell < 7 and g["board"][r * 7 + cell] == " "]
                    cell = free[-1] if free else None
                if cell is None or g["board"][cell] != " ":
                    return
                g["board"] = b = g["board"][:cell] + mark + g["board"][cell + 1:]
                g["turn"] = "O" if mark == "X" else "X"
                rows, cols, need = (6, 7, 4) if g["kind"] == "c4" else (3, 3, 3)
                game = GAME_NAMES[g["kind"]]
                won = any(
                    all(0 <= r + dr * k < rows and 0 <= c + dc * k < cols and b[(r + dr * k) * cols + c + dc * k] == mark
                        for k in range(need))
                    for r in range(rows) for c in range(cols) for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)))
                if won:
                    self._end_game_locked(g, mark)
                    loser = g["o_name"] if mark == "X" else g["x_name"]
                    self._game_news(g, f"🏆 {me['username']} beat {loser} at {game}")
                elif " " not in b:
                    self._end_game_locked(g, "draw")
                    self._game_news(g, f"{g['x_name']} and {g['o_name']} drew at {game}")
                else:
                    self._send_game(g)
            elif cmd == "/ttt_quit" and me["uid"] in (g["x"], g["o"]):
                self._end_game_locked(g, "left")

    # ------------------------------------------------------------------
    #  Who may do what (V3.4.0). The host decides, for everyone or for one person.
    # ------------------------------------------------------------------
    def _can(self, sock, right):
        c = self.clients.get(sock)
        if not c or right == "board" and not self.board_on:
            return False
        if c["is_host"]:
            return True
        own = c["rights"].get(right)
        if own is not None:
            return own
        level = self.rights[right]
        return level == "everyone" or (level == "operators" and c["is_op"])

    def _blocked(self, sock, text):
        """True, after telling the person, when the host doesn't allow them to do this."""
        low = text.lower()
        word, _, arg = low.partition(" ")
        right = LINE_RIGHTS.get(low.partition(":")[0]) or COMMAND_RIGHTS.get(word)
        if word in ("/sketch", "/timer") and arg.strip() == "stop" or word == "/todo" and not arg.strip():
            right = None
        if right is None:
            right = next((r for start, r in POWER_COMMANDS if low.startswith(start)), None)
        c = self.clients[sock]
        if right == "board" and self.sketch and self.sketch["drawer"] == c["uid"]:
            return False           # the artist in draw and guess always has the pen
        if right is None or self._can(sock, right):
            return False
        if right != "board" or time.time() - c.get("told_board", 0) > 5:
            if right == "board":
                c["told_board"] = time.time()
            if right == "board" and not self.board_on:
                self._tell(sock, "Error: The whiteboard is turned off.")
            elif right in POWERS and not c["is_op"]:
                self._tell(sock, f"Error: Operator privileges required for {word}.")
            else:
                self._tell(sock, f"Error: The host has not allowed you to {RIGHTS[right][1]}.")
        return True

    def _clean_rights(self, saved):
        """The room's rules from a saved file, with anything unknown left out."""
        out = {r: default for r, (default, _, _) in RIGHTS.items()}
        out.update({r: v for r, v in saved.items() if r in RIGHTS and v in RIGHT_LEVELS and not (r in POWERS and v == "everyone")})
        return out

    def _handle_rights(self, sock, cmd, arg):
        if cmd == "/perms":
            with self.lock:
                ops = [c["username"] + (" (host)" if c["is_host"] else "") for c in self.clients.values() if c["is_op"]]
                lines = ["[Permissions]", "  Operators: " + ", ".join(ops)]
                lines += [f"  {r} - {RIGHTS[r][2]}: {RIGHT_LEVELS[self.rights[r]]}" for r in RIGHTS]
                for c in self.clients.values():
                    lines += [f"  {c['username']}: {r} {'allowed' if yes else 'not allowed'}" for r, yes in c["rights"].items()]
            self._tell(sock, "\n".join(lines + ["[End Of Permissions]"]))
            return
        if not self.clients[sock]["is_host"]:
            self._tell(sock, "Error: Only the host can change permissions.")
            return
        words = arg.split(None, 2)
        right = words[0].lower() if words else ""
        value = words[1].lower() if len(words) > 1 else ""
        if cmd == "/allow":
            if right not in RIGHTS or value not in RIGHT_LEVELS or (right in POWERS and value == "everyone"):
                self._tell(sock, f"Usage: /allow <{' | '.join(RIGHTS)}> <everyone | operators | host>   ({', '.join(POWERS)} can't be given to everyone)")
                return
            with self.lock:
                self.rights[right] = value
                self._tell(sock, f"SYS_ALERT:** {RIGHTS[right][2]}: {RIGHT_LEVELS[value].lower()} **")
                self._broadcast(self._users_line())
            return
        other_sock, other = self._find_user(words[2]) if len(words) > 2 else (None, None)
        if right not in RIGHTS or right in POWERS or value not in ("yes", "no", "auto") or not other:
            self._tell(sock, f"Usage: /permit <{' | '.join(r for r in RIGHTS if r not in POWERS)}> <yes | no | auto> <user>")
        elif other["is_host"]:
            self._tell(sock, "Error: The host can always do everything.")
        else:
            with self.lock:
                if value == "auto":
                    other["rights"].pop(right, None)
                else:
                    other["rights"][right] = value == "yes"
                now = self._can(other_sock, right)
                self._tell(other_sock, f"SYS_ALERT:** You can {'now' if now else 'no longer'} {RIGHTS[right][1]} **")
                self._tell(sock, f"SYS_ALERT:** {other['username']} can {'now' if now else 'no longer'} {RIGHTS[right][1]} **")
                self._broadcast(self._users_line())

    # ------------------------------------------------------------------
    #  Commands added in V3.0.0. Returns True when the line was dealt with.
    # ------------------------------------------------------------------
    def _handle_v3_command(self, sock, username, text):
        cmd, _, arg = text.partition(" ")
        cmd, arg = cmd.lower(), arg.strip()
        me = self.clients[sock]
        admin = self._is_admin(sock)

        def need_admin():
            if not admin:
                self._tell(sock, f"Error: Operator privileges required for {cmd}.")
            return admin

        if cmd in ("/reply", "/edit"):
            ref, _, body = arg.partition(" ")
            if not body.strip():
                self._tell(sock, f"Usage: {cmd} <message number | last> <text>")
                return True
            if ref.lower() == "last" and cmd == "/edit":
                mine = [i for i, m in self.messages.items() if m["uid"] == me["uid"] and m["kind"] in ("chat", "me")]
                ref = str(mine[-1]) if mine else ref
            self._handle_say(sock, json.dumps({"text": body, cmd[1:]: ref}))

        elif cmd == "/delete":
            m = self._find_message(sock, arg)
            if m:
                if m["uid"] != me["uid"] and not self._can(sock, "moderate"):
                    self._tell(sock, "Error: You can only delete your own messages.")
                    return True
                with self.lock:
                    self.messages.pop(m["id"], None)
                    self.voices.pop(m["id"], None)
                    self.photos.pop(m["id"], None)
                    if m.get("file"):
                        self.shared_files.pop(m["file"]["fid"], None)
                    self._broadcast(f"MSG_DEL:{m['id']}\n")
                    if self.pinned and self.pinned["id"] == m["id"]:
                        self.pinned = None
                        self._broadcast("PIN:null\n")

        elif cmd == "/react":
            ref, _, emoji = arg.partition(" ")
            emoji = emoji.strip()
            if emoji not in REACTIONS:
                self._tell(sock, "Usage: /react <message number | last> <" + " ".join(REACTIONS) + ">")
                return True
            m = self._find_message(sock, ref)
            if m:
                with self.lock:
                    who = m["re"].setdefault(emoji, {})
                    if who.pop(me["uid"], None) is None:
                        who[me["uid"]] = username
                    self._send_update(m)

        elif cmd in ("/warn", "/unwarn"):            # who may do this was checked in _blocked
            self._handle_warning(sock, cmd, arg)

        elif cmd == "/whiteboard":
            self._handle_whiteboard(sock, arg)

        elif cmd == "/lives":
            self._handle_lives(sock, arg)

        elif cmd in ("/perms", "/allow", "/permit"):
            self._handle_rights(sock, cmd, arg)

        elif cmd == "/pin":           # who may do this was checked in _blocked
            m = self._find_message(sock, arg or "last")
            if m:
                label = m["text"] or message_label(m)
                with self.lock:
                    self.pinned = {"id": m["id"], "user": m["user"], "text": " ".join(label.split())[:200]}
                    self._broadcast("PIN:" + json.dumps(self.pinned) + "\n")
                    self._broadcast(f"SYS_ALERT:** {username} pinned a message **\n")

        elif cmd == "/unpin":
            with self.lock:
                if self.pinned:
                    self.pinned = None
                    self._broadcast("PIN:null\n")
                    self._broadcast(f"SYS_ALERT:** {username} unpinned the message **\n")
                else:
                    self._tell(sock, "Error: No message is pinned.")

        elif cmd == "/poll":
            parts = [re.sub(r"\s+", " ", p).strip()[:120] for p in arg.split("|")]
            parts = [p for p in parts if p]
            if not 3 <= len(parts) <= 11:
                self._tell(sock, "Usage: /poll <question> | <option 1> | <option 2> ... (2 to 10 options)")
            elif self._may_talk(sock):
                self._post(sock, parts[0], kind="poll",
                           poll={"opts": [self._censor(o) for o in parts[1:]], "votes": {}, "closed": False})

        elif cmd == "/vote":
            ref, _, choice = arg.partition(" ")
            m = self._find_message(sock, ref)
            if m:
                poll = m.get("poll")
                choice = choice.strip()
                if not poll or not choice.isdecimal() or not 1 <= int(choice) <= len(poll["opts"]):
                    self._tell(sock, "Usage: /vote <poll number | last> <option number>")
                elif poll["closed"]:
                    self._tell(sock, "Error: That poll is closed.")
                else:
                    with self.lock:
                        if poll["votes"].get(me["uid"]) == int(choice) - 1:
                            del poll["votes"][me["uid"]]     # voting for the same option again takes it back
                        else:
                            poll["votes"][me["uid"]] = int(choice) - 1
                        self._send_update(m)

        elif cmd == "/endpoll":
            m = self._find_message(sock, arg or "last")
            if m:
                if not m.get("poll"):
                    self._tell(sock, "Usage: /endpoll <poll number>")
                elif m["uid"] != me["uid"] and not admin:
                    self._tell(sock, "Error: Only the poll's creator or an operator can close it.")
                else:
                    with self.lock:
                        m["poll"]["closed"] = True
                        self._send_update(m)

        elif cmd == "/me":
            if not arg:
                self._tell(sock, "Usage: /me <action>   for example: /me waves")
            elif not self._sketch_guess(sock, arg) and self._may_talk(sock):
                self._post(sock, arg[:MAX_MESSAGE_LEN], kind="me")

        elif cmd in ("/roll", "/flip", "/8ball", "/rps"):
            if cmd == "/roll":
                dice = re.fullmatch(r"(\d{0,2})d(\d{1,4})", (arg or "1d6").lower())
                if not dice or not 1 <= int(dice.group(1) or 1) <= 20 or int(dice.group(2)) < 2:
                    self._tell(sock, "Usage: /roll or /roll 2d20 (up to 20 dice)")
                    return True
                n, sides = int(dice.group(1) or 1), int(dice.group(2))
                rolls = [secrets.randbelow(sides) + 1 for _ in range(n)]
                out = f"rolled {n}d{sides}: {' + '.join(map(str, rolls))}" + (f" = {sum(rolls)}" if n > 1 else "") + " 🎲"
            elif cmd == "/flip":
                out = f"flipped a coin: {secrets.choice(('Heads', 'Tails'))}"
            elif cmd == "/rps":
                out = f"threw {secrets.choice(('rock', 'paper', 'scissors'))}"
            else:
                if not arg:
                    self._tell(sock, "Usage: /8ball <question>")
                    return True
                out = f"asked: {arg[:300]} 🎱 " + secrets.choice((
                    "Yes, definitely.", "Without a doubt.", "Most likely.", "Ask again later.", "Hard to say.",
                    "Don't count on it.", "Very doubtful.", "No."))
            if self._may_talk(sock):
                self._post(sock, out, kind="me")

        elif cmd == "/nick":
            new = clean_username(arg)
            with self.lock:
                if not new:
                    self._tell(sock, "Usage: /nick <new name>")
                elif any(rec["username"] == new.lower() for rec in self.banned_records):
                    self._tell(sock, "Error: That name is banned from this room.")
                elif any(c is not me and c["username"].lower() == new.lower() for c in self.clients.values()):
                    self._tell(sock, f"Error: The name '{new}' is already taken.")
                elif new != username:
                    me["username"] = new
                    for f in self.shared_files.values():
                        if f["owner_sock"] is sock:
                            f["owner_name"] = new
                    self._tell(sock, f"NICK:{new}")
                    self._broadcast(f"SYS_ALERT:** {username} is now known as {new} **\n")

        elif cmd == "/unshare":
            arg = arg.lstrip("#")
            f = self.shared_files.get(int(arg)) if arg.isdecimal() else None
            if not f or not self._may_see(sock, f["mid"]):
                self._tell(sock, "Usage: /unshare <file ID>   (see /files)")
            elif f["owner_sock"] is not sock and not admin:
                self._tell(sock, "Error: Only the person who shared a file or an operator can remove it.")
            else:
                with self.lock:
                    self._remove_file_locked(int(arg), f"{username} stopped sharing it")

        elif cmd == "/filter":
            if need_admin():
                action, _, word = arg.partition(" ")
                word = word.strip().lower()
                with self.lock:
                    if action == "add" and word and len(self.word_filter) < 200:
                        self.word_filter.add(word[:50])
                        self._tell(sock, f"[Operator Info] '{word}' will be hidden in new messages.")
                    elif action == "remove" and word in self.word_filter:
                        self.word_filter.discard(word)
                        self._tell(sock, f"[Operator Info] '{word}' is allowed again.")
                    elif action == "list":
                        self._tell(sock, "[Operator Info] Filtered words: " + (", ".join(sorted(self.word_filter)) or "(none)"))
                    else:
                        self._tell(sock, "Usage: /filter add <word>, /filter remove <word> or /filter list")

        elif cmd == "/slowmode":
            if need_admin():
                if arg.isdecimal() and int(arg) <= 3600:
                    self.slowmode = int(arg)
                    state = f"on: members can post every {arg} second(s)" if self.slowmode else "off"
                    self._tell(sock, f"SYS_ALERT:** Slow mode is {state} **")
                else:
                    self._tell(sock, "Usage: /slowmode <seconds, 0 to turn off>")

        elif cmd == "/uptime":
            s = int(time.time() - self.started_at)
            self._tell(sock, f"[Server Info] Room open for {s // 3600}h {s % 3600 // 60}m {s % 60}s, "
                             f"{self.next_message_id - 1} message(s) sent.")

        elif cmd in ("/ttt", "/c4", "/ttt_accept", "/ttt_move", "/ttt_quit"):
            self._handle_game(sock, cmd, arg)

        elif cmd == "/clear_board":
            if need_admin():
                with self.lock:
                    self.strokes.clear()
                    self.board_texts.clear()
                    self.stroke_points = 0
                    self._broadcast("DRAW_CLEAR\n")
        else:
            return self._handle_v31_command(sock, username, cmd, arg)
        return True

    # ------------------------------------------------------------------
    #  Added in V3.1.0: name matching, scores, to-do list, timer, rooms that are remembered
    # ------------------------------------------------------------------
    def _exact_first(self, query):
        """Members with an exact name match first, so 'Bo' never reaches 'Bob' by accident."""
        q = query.strip().lower()
        return sorted(self.clients.items(), key=lambda item: item[1]["username"].lower() != q)

    def _todo_line(self):
        return "TODO:" + json.dumps(self.todos) + "\n"

    def _timer_line(self):
        t = self.timer
        return "TIMER:" + json.dumps({"label": t["label"], "left": max(0, t["ends"] - time.time())} if t else None) + "\n"

    def _tick_extras(self):
        """Called a few times a second with the lock held."""
        now = time.time()
        if self.timer and now >= self.timer["ends"]:
            label, self.timer = self.timer["label"], None
            self._broadcast("TIMER:null\n")
            self._broadcast(f"TIMER_DONE:{label}\n")
        self._tick_tables()
        g = self.sketch
        if g:
            if g["phase"] == "draw":
                if self._sock_of(g["drawer"]) is None:
                    self._end_sketch_round("the artist left")
                elif now >= g["ends"]:
                    self._end_sketch_round("time is up")
            elif now >= g["ends"]:
                self._next_sketch_round()
        if self.save_path and now - self.last_saved > 10:
            self._save_room()

    _SAVED = ("motd", "history_size", "slowmode", "max_users", "join_muted", "banned_records", "todos", "rights", "live_mode")

    def _save_room(self):
        """Write the room's rules to disk if they changed. Passwords and chat are never written."""
        self.last_saved = time.time()
        with self.lock:
            data = {k: getattr(self, k) for k in self._SAVED}
            data["word_filter"] = sorted(self.word_filter)
            text = json.dumps(data, indent=2)
        if text == self.saved_text:
            return
        try:
            with open(self.save_path + ".tmp", "w", encoding="utf-8") as f:
                f.write(text)
            os.replace(self.save_path + ".tmp", self.save_path)
            self.saved_text = text
        except OSError:
            pass

    def remember_as(self, path):
        """Load the rules saved for this room earlier, and keep saving them from now on."""
        self.save_path = path
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            for k in self._SAVED:
                if type(data.get(k)) is type(getattr(self, k)):
                    setattr(self, k, data[k])
            self.rights = self._clean_rights(self.rights)
            self.live_mode = self.live_mode if self.live_mode in LIVE_MODES else "normal"
            self.word_filter = {str(w) for w in data.get("word_filter", [])}
            self.banned_records = [r for r in self.banned_records if {"username", "ip", "email"} <= set(r)]
            self.todos = [t for t in self.todos if {"id", "text", "done", "by"} <= set(t)]
            self.next_todo_id = max([t["id"] for t in self.todos], default=0) + 1
        except (OSError, ValueError, TypeError, AttributeError):
            pass      # nothing saved yet, or the file is damaged: start fresh

    # ------------------------------------------------------------------
    #  Voice messages
    # ------------------------------------------------------------------
    def _handle_voice(self, sock, payload):
        try:
            d = json.loads(payload)
            data, bars = d["data"], str(d["bars"])
            size = len(base64.b64decode(data, validate=True))
        except (ValueError, KeyError, TypeError):
            return
        ok, group = self._group_for(sock, d)
        if not ok:
            return
        if not 0 < size <= MAX_VOICE_BYTES or not re.fullmatch("[▁▂▃▄▅▆▇█]{1,40}", bars) or not self._may_talk(sock):
            return
        with self.lock:
            self.voices[self.next_message_id] = data
            while sum(map(len, self.voices.values())) > 24_000_000:      # the oldest recordings go first
                self.voices.popitem(last=False)
            self._post(sock, "", kind="voice", group=group, voice={"secs": round(size * 2 / VOICE_RATE, 1), "bars": bars})

    def _send_voice(self, sock, ref):
        c = self.clients[sock]
        if not ref.isdecimal() or time.time() - c.get("last_voice", 0) < 0.2:
            return
        c["last_voice"] = time.time()
        data = self.voices.get(int(ref)) if self._may_see(sock, int(ref)) else None
        if data:
            self._tell(sock, "VOICE_DATA:" + json.dumps({"id": int(ref), "data": data}))
        else:
            self._tell(sock, "Error: That recording is too old and is no longer stored.")

    def _handle_photo(self, sock, payload):
        try:
            d = json.loads(payload)
            raw = base64.b64decode(d["data"], validate=True)
            caption = re.sub(r"[\x00-\x1f\x7f]", " ", str(d.get("text", ""))).strip()[:500]
        except (ValueError, KeyError, TypeError, AttributeError):
            return
        size = jpeg_size(raw)
        if not size or max(size) > 2000 or len(raw) > MAX_PHOTO_BYTES:
            self._tell(sock, "Error: That picture could not be sent.")
            return
        ok, group = self._group_for(sock, d)
        if not ok or (group is None and self._sketch_guess(sock, caption)) or not self._may_talk(sock):
            return
        with self.lock:
            self.photos[self.next_message_id] = d["data"]
            while sum(map(len, self.photos.values())) > 48_000_000:      # the oldest pictures go first
                self.photos.popitem(last=False)
            self._post(sock, caption, kind="photo", group=group, photo={"w": size[0], "h": size[1]})

    def _send_photo(self, sock, ref):
        data = self.photos.get(int(ref)) if ref.isdecimal() and self._may_see(sock, int(ref)) else None
        self._tell(sock, "PHOTO_DATA:" + json.dumps({"id": int(ref) if ref.isdecimal() else 0, "data": data or ""}))

    # ------------------------------------------------------------------
    #  Game tables: somebody creates a game, others join or watch
    # ------------------------------------------------------------------
    def _update_table_message(self, t):
        group = self.groups.get(t.get("gc"))
        if t.get("gc") is None:
            m = self.messages.get(t.get("mid"))
        else:
            m = next((m for m in group["log"] if m["id"] == t["mid"]), None) if group else None
        if m:
            m["table"].update(players=t["shown"], state=t["state"])
            if group:
                self._send_to_group(group, "GROUP_UPD:" + json.dumps({"gid": group["id"], "m": self._public_message(m)}))
            else:
                self._send_update(m)

    def _create_table(self, sock, game, only=None, group=None):
        """A game with a 'group' belongs to that group chat: only its members see it, join it or hear how it ended."""
        me = self.clients[sock]
        gc = group["id"] if group else None
        for t in [t for t in self.tables.values() if t["owner"] == me["uid"] and t["state"] == "open" and t["game"] == game and t["gc"] == gc]:
            self._close_table(t, "replaced by a new table")
        for g in [g for g in self.games.values() if g["x"] == me["uid"] and not g["started"] and g.get("gc") == gc]:
            self._end_game_locked(g, "left")
        if len(self.tables) + len(self.games) >= 30:
            self._tell_player(sock, gc, "Error: There are too many open games. Finish one first.")
            return
        gid = self.next_game_id
        self.next_game_id += 1
        # A game for the people in 'only' is not shown in the chat
        m = {"id": None} if only else self._post(sock, "", kind="game", group=group, table={"gid": gid, "game": game, "players": [me["username"]], "state": "open",
                                                     "max": TABLE_GAMES[game][1]})
        if game in GAME_NAMES:       # tic-tac-toe and Connect Four use the same code as an invitation
            self.games[gid] = {"id": gid, "x": me["uid"], "o": None, "x_name": me["username"], "o_name": "",
                               "board": " " * (9 if game == "ttt" else 42), "turn": "X", "kind": game, "over": None,
                               "started": False, "clock": me["move_timer"], "mid": m["id"], "shown": [me["username"]], "state": "open", "gc": gc}
            self._tell_player(sock, gc, "Your game opens as soon as somebody joins" if group else "SYS_ALERT:** Your game opens as soon as somebody joins **")
            return
        t = self.tables[gid] = {"id": gid, "game": game, "owner": me["uid"], "players": [me["uid"]],
                                "names": {me["uid"]: me["username"]}, "shown": [me["username"]], "watchers": set(),
                                "state": "open", "mid": m["id"], "away": {}, "result": None, "only": only, "gc": gc, "clock": me["move_timer"]}
        if game == "chess":
            t.update(chess=Chess(), offer=None)
        elif game == "pong":
            t["pong"] = new_pong()
        elif game == "snake":
            t["boards"] = {me["uid"]: new_snake()}
            threading.Thread(target=self._run_snake, args=(t,), daemon=True).start()
        elif game == "pool":
            t["pool"] = {"balls": new_pool(), "turn": 0, "groups": [None, None], "hand": False, "broken": False, "busy": False, "note": "", "shots": 0}
        else:
            t.update(seats={}, deck=[], dealer=[], phase="bet", turn=None, ends=0)
            self._bj_sit(t, me["uid"])
        self._send_table(t, only=me["uid"], show=True)
        return t

    def _table_state(self, t, uid):
        out = {"gid": t["id"], "game": t["game"], "state": t["state"], "result": t["result"], "playing": uid in t["players"], "left": self._table_clock(t)}
        if t["game"] == "chess":
            c = t["chess"]
            seat = t["players"].index(uid) if uid in t["players"] else None
            my_turn = t["state"] == "playing" and seat == (0 if c.white else 1)
            out.update(board="".join(c.board), white=c.white, you=None if seat is None else "wb"[seat], last=c.last,
                       names=[t["names"][p] for p in t["players"]], history=c.history[-200:], my_turn=my_turn,
                       legal=c.legal() if my_turn else [], offered=t["offer"] is not None and t["offer"] != uid and seat is not None,
                       check=c.board.index("K" if c.white else "k") if c.in_check(c.white) else None)
        elif t["game"] == "snake":
            out["boards"] = [{"u": p, "name": t["names"][p], **{k: t["boards"][p][k] for k in ("cells", "food", "on", "best")}} for p in t["players"]]
        elif t["game"] in ("pong", "pool"):
            seat = t["players"].index(uid) if uid in t["players"] else None
            out.update(seat=seat, names=[t["names"][p] for p in t["players"]])
            if t["game"] == "pool":
                g = t["pool"]
                out.update({k: g[k] for k in ("balls", "turn", "groups", "hand", "note")},
                           my_turn=t["state"] == "playing" and seat == g["turn"], film=t.get("film"))
        else:
            hide = t["phase"] == "play"
            dealer = [t["dealer"][0], "?"] if hide else t["dealer"]
            out.update(phase=t["phase"], left=max(0, t["ends"] - time.time()) if t["ends"] else None,
                       dealer=dealer, dealer_total=hand_total(dealer[:1] if hide else dealer),
                       my_turn=t["phase"] == "play" and t["turn"] == uid,
                       seats=[dict(s, name=t["names"][p], total=hand_total(s["cards"]), you=p == uid, turn=t["turn"] == p)
                              for p, s in t["seats"].items()])
        return out

    def _send_table(self, t, only=None, show=False):
        """Send the table to everyone at it. 'show' asks the app to open its window."""
        for uid in ([only] if only is not None else set(t["players"]) | t["watchers"]):
            s = self._sock_of(uid)
            if s:
                try:
                    self._tell(s, "TABLE:" + json.dumps(dict(self._table_state(t, uid), show=show)))
                except OSError:
                    pass

    def _close_table(self, t, why):
        t["state"], t["result"] = "over", why
        self.tables.pop(t["id"], None)
        self._update_table_message(t)
        self._send_table(t)

    def _handle_table(self, sock, cmd, arg):
        me = self.clients[sock]
        uid, name = me["uid"], me["username"]
        parts = arg.lower().split()
        with self.lock:
            if cmd == "/game":
                game = {"tictactoe": "ttt", "tic-tac-toe": "ttt", "connect4": "c4", "connectfour": "c4", "bj": "blackjack",
                        "black": "blackjack"}.get(parts[0] if parts else "", parts[0] if parts else "")
                if game in TABLE_GAMES:
                    if self._may_talk(sock):
                        if len(parts) > 1 and game != "snake":
                            self._invite_to_game(sock, game, arg.split(None, 1)[1])
                        else:
                            self._create_table(sock, game)
                else:
                    self._tell(sock, "Usage: /game <chess | blackjack | pong | pool | snake | ttt | c4>")
                return
            gid = int(parts[0]) if parts and parts[0].isdecimal() else None
            g = self.games.get(gid)
            if g is not None and not self._in_game_group(g, uid):
                g = None
            if g is not None and g.get("mid"):
                if cmd == "/table_join" and not g["started"] and g["x"] != uid:
                    g.update(o=uid, o_name=name, started=True, state="playing", shown=[g["x_name"], name])
                    self._update_table_message(g)
                    self._send_game(g)
                elif cmd == "/table_leave" and uid in (g["x"], g["o"]):
                    self._end_game_locked(g, "left")
                return
            t = self.tables.get(gid)
            if t is None or not self._in_game_group(t, uid):
                self._tell(sock, "Error: That game is over.")
                return
            seated = uid in t["players"]
            if t["only"] is not None and not seated and uid not in t["only"]:
                self._tell(sock, "Error: That game is only for the people who were invited.")
                return
            if cmd == "/table_watch" or (cmd == "/table_join" and seated):
                if not seated:
                    t["watchers"].add(uid)
                self._send_table(t, only=uid, show=True)
            elif cmd == "/table_join":
                if len(t["players"]) >= TABLE_GAMES[t["game"]][1]:
                    self._tell_player(sock, t["gc"], "Error: That table is full, but you can still watch.")
                    return
                t["watchers"].discard(uid)
                t["players"].append(uid)
                t["names"][uid] = name
                if t["game"] == "snake":
                    t["boards"][uid] = new_snake()
                elif t["game"] != "blackjack":
                    if secrets.randbelow(2):
                        t["players"].reverse()       # who starts is chosen at random
                    t["state"] = "playing"
                    if t["game"] == "pong":
                        t["pong"]["moved"] = [time.time() + 3] * 2
                        threading.Thread(target=self._run_pong, args=(t,), daemon=True).start()
                else:
                    self._bj_sit(t, uid)
                t["shown"] = [t["names"][p] for p in t["players"]]
                self._update_table_message(t)
                self._send_table(t, only=uid, show=True)
                self._send_table(t)
            elif cmd == "/table_leave":
                if seated:
                    self._leave_table(t, uid, "left")
                else:
                    t["watchers"].discard(uid)
            elif cmd == "/table_do" and seated and len(parts) > 1:
                {"chess": self._chess_action, "blackjack": self._bj_action, "pong": self._pong_action, "pool": self._pool_action, "snake": self._snake_action}[t["game"]](t, uid, parts[1:])

    def _leave_table(self, t, uid, why):
        if t["game"] not in ("blackjack", "snake"):
            if t["state"] == "playing":
                self._end_match(t, winner=t["players"][1 - t["players"].index(uid)], why=f"{t['names'][uid]} {why}")
            else:
                self._close_table(t, "The table was closed")
            return
        t["players"].remove(uid)
        t["seats" if t["game"] == "blackjack" else "boards"].pop(uid)
        t["shown"] = [t["names"][p] for p in t["players"]]
        s = self._sock_of(uid)
        if s:
            self._tell(s, "TABLE:" + json.dumps({"gid": t["id"], "game": t["game"], "closed": True}))
        if not t["players"]:
            self._close_table(t, "Everyone left the table")
            return
        self._update_table_message(t)
        if t["game"] == "snake":
            self._send_table(t)
            return
        if t["phase"] == "play" and t["turn"] == uid:
            self._bj_next(t)
        elif t["phase"] == "bet":
            self._bj_check_bets(t)
        self._send_table(t)

    def _tick_tables(self):
        now = time.time()
        for t in list(self.tables.values()):
            for uid in list(t["players"]):
                if self._sock_of(uid) is not None:
                    t["away"].pop(uid, None)
                elif now - t["away"].setdefault(uid, now) > 45 and t["id"] in self.tables:
                    self._leave_table(t, uid, "lost the connection")
            if t["game"] == "blackjack" and t["id"] in self.tables and t["ends"] and now >= t["ends"]:
                if t["phase"] == "bet":
                    self._bj_deal(t)
                elif t["phase"] == "play":
                    t["seats"][t["turn"]]["state"] = "late"
                    self._bj_next(t)
                else:
                    self._bj_new_round(t)
                self._send_table(t)
        self._tick_clocks()

    def _resend_tables(self, uid):
        for t in self.tables.values():
            if uid in t["players"] or uid in t["watchers"]:
                self._send_table(t, only=uid)

    # --- chess ---------------------------------------------------------
    def _end_match(self, t, winner=None, why=""):
        if winner is None:
            text = f"Draw: {why}"
            self._game_news(t, f"{' and '.join(t['shown'])} drew at {TABLE_GAMES[t['game']][0].lower()} ({why})")
        else:
            text = f"{t['names'][winner]} wins: {why}"
            loser = next(t["names"][p] for p in t["players"] if p != winner)
            self._game_news(t, f"🏆 {t['names'][winner]} beat {loser} at {TABLE_GAMES[t['game']][0].lower()} ({why})")
        self._close_table(t, text)

    def _chess_action(self, t, uid, parts):
        if t["state"] != "playing":
            return
        c = t["chess"]
        seat = t["players"].index(uid)
        if parts[0] == "resign":
            self._end_match(t, winner=t["players"][1 - seat], why=f"{t['names'][uid]} resigned")
            return
        if parts[0] == "draw":
            if t["offer"] is not None and t["offer"] != uid:
                self._end_match(t, why="agreed")
            else:
                t["offer"] = uid
                self._send_table(t)
            return
        if parts[0] != "move" or len(parts) < 3 or seat != (0 if c.white else 1):
            return
        if not (parts[1].isdecimal() and parts[2].isdecimal()):
            return
        move = (int(parts[1]), int(parts[2]), parts[3] if len(parts) > 3 else "")
        if move not in c.legal():
            return
        end = c.play(move)
        if t["offer"] != uid:
            t["offer"] = None        # playing on declines the other player's offer
        if end == "win":
            self._end_match(t, winner=uid, why="checkmate")
        elif end:
            self._end_match(t, why=end[6:])
        else:
            self._send_table(t)

    # --- blackjack (play chips only) -------------------------------------
    def _bj_sit(self, t, uid):
        t["seats"][uid] = {"chips": 1000, "bet": 0, "cards": [], "state": "wait", "result": ""}

    def _bj_draw(self, t):
        if not t["deck"]:
            t["deck"] = [r + s for r in ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K") for s in "SHDC"] * 4
            secrets.SystemRandom().shuffle(t["deck"])
        return t["deck"].pop()

    def _bj_new_round(self, t):
        if len(t["deck"]) < 70:
            t["deck"] = []
        t.update(phase="bet", ends=0, dealer=[], turn=None)
        for s in t["seats"].values():
            s.update(bet=0, cards=[], state="wait", result="")
            if s["chips"] < 10:
                s.update(chips=500, result="Here are 500 new chips")

    def _bj_check_bets(self, t):
        """Deal when everyone has bet. The first bet starts a countdown, so nobody has to wait long."""
        bets = [s["bet"] > 0 for s in t["seats"].values()]
        if bets and all(bets):
            self._bj_deal(t)
        elif any(bets) and not t["ends"]:
            t["ends"] = time.time() + 20
        elif not any(bets):
            t["ends"] = 0

    def _bj_deal(self, t):
        t["phase"], t["ends"] = "play", 0
        for s in t["seats"].values():
            if s["bet"]:
                s["cards"] = [self._bj_draw(t), self._bj_draw(t)]
                s["state"] = "blackjack" if hand_total(s["cards"]) == 21 else "play"
        t["dealer"] = [self._bj_draw(t), self._bj_draw(t)]
        self._bj_next(t)

    def _bj_next(self, t):
        """Give the turn to the next player, or let the dealer finish the round."""
        t["turn"] = next((p for p in t["players"] if t["seats"][p]["state"] == "play"), None)
        if t["turn"] is not None and hand_total(t["dealer"]) != 21:
            t["ends"] = time.time() + MOVE_SECONDS if t["clock"] else 0
            return
        played = [s for s in t["seats"].values() if s["bet"]]
        if any(s["state"] in ("stand", "play") for s in played):
            while hand_total(t["dealer"]) < 17:
                t["dealer"].append(self._bj_draw(t))
        bank = hand_total(t["dealer"])
        bank_bj = bank == 21 and len(t["dealer"]) == 2
        for s in played:
            mine = hand_total(s["cards"])
            if s["state"] == "late":
                back, text = 0, "Out of time"
            elif s["state"] == "blackjack":
                back, text = (s["bet"], "Push") if bank_bj else (s["bet"] * 5 // 2, "Blackjack!")
            elif mine > 21:
                back, text = 0, "Bust"
            elif bank_bj or (bank <= 21 and bank > mine):
                back, text = 0, "Lost"
            elif bank > 21 or mine > bank:
                back, text = s["bet"] * 2, "Won"
            else:
                back, text = s["bet"], "Push"
            s["chips"] += back
            s["result"] = f"{text} {back - s['bet']:+d}" if back != s["bet"] else text
        t.update(phase="done", turn=None, ends=time.time() + 7)

    def _bj_action(self, t, uid, parts):
        s = t["seats"][uid]
        if parts[0] == "bet" and t["phase"] == "bet" and not s["bet"] and len(parts) > 1 and parts[1].isdecimal():
            bet = min(int(parts[1]), s["chips"])
            if bet < 1:
                return
            s.update(bet=bet, chips=s["chips"] - bet, result="")
            self._bj_check_bets(t)
        elif t["phase"] == "play" and t["turn"] == uid and parts[0] in ("hit", "stand", "double"):
            if parts[0] == "double":
                if len(s["cards"]) != 2 or s["chips"] < s["bet"]:
                    return
                s["chips"] -= s["bet"]
                s["bet"] *= 2
            if parts[0] != "stand":
                s["cards"].append(self._bj_draw(t))
            total = hand_total(s["cards"])
            if total > 21:
                s["state"] = "bust"
            elif parts[0] != "hit" or total == 21:
                s["state"] = "stand"
            if s["state"] == "play":
                t["ends"] = time.time() + 30
            else:
                self._bj_next(t)
        else:
            return
        self._send_table(t)

    # --- pong ----------------------------------------------------------
    def _run_pong(self, t):
        """One thread for each game of pong. It moves the ball and sends the picture 30 times a second."""
        p, last, sent = t["pong"], time.perf_counter(), 0.0
        while self.running and t["state"] == "playing":
            time.sleep(0.012)
            now = time.perf_counter()
            dt, last = min(0.1, now - last), now
            with self.lock:
                if t["state"] != "playing" or t["id"] not in self.tables:
                    return
                socks = [self._sock_of(uid) for uid in t["players"]]
                if None in socks:
                    continue         # somebody dropped out for a moment, so the game waits
                scored = pong_step(p, dt)
                if scored is not None and p["score"][scored] >= PONG_GOAL:
                    winner = t["players"][scored]
                    self._end_match(t, winner=winner, why=f"{max(p['score'])} - {min(p['score'])}")
                    return
                if now - sent < 1 / 32 and scored is None:
                    continue
                sent = now
                line = "BALL:" + json.dumps({"gid": t["id"], "b": [round(v, 1) for v in p["ball"]], "p": [round(v) for v in p["pads"]],
                                             "s": p["score"], "w": round(max(0, p["wait"]), 2)})
                for s in socks + [self._sock_of(uid) for uid in t["watchers"]]:
                    if s:
                        try:
                            self._tell(s, line)
                        except OSError:
                            pass

    def _move_bat(self, sock, text):
        gid, _, y = text.partition(":")
        t = self.tables.get(int(gid)) if gid.isdecimal() else None
        uid = self.clients[sock]["uid"]
        if t and t["game"] == "pong" and uid in t["players"] and re.fullmatch(r"\d{1,4}", y):
            t["pong"]["pads"][t["players"].index(uid)] = min(PONG_H - PONG_PAD / 2, max(PONG_PAD / 2, int(y)))
            t["pong"]["moved"][t["players"].index(uid)] = time.time()

    def _pong_action(self, t, uid, parts):
        if parts[0] == "resign" and t["state"] == "playing":
            self._end_match(t, winner=t["players"][1 - t["players"].index(uid)], why=f"{t['names'][uid]} gave up")

    # --- pool ----------------------------------------------------------
    def _pool_action(self, t, uid, parts):
        g, seat = t["pool"], t["players"].index(uid)
        if t["state"] != "playing":
            return
        if parts[0] == "resign":
            self._end_match(t, winner=t["players"][1 - seat], why=f"{t['names'][uid]} gave up")
            return
        if parts[0] != "shoot" or seat != g["turn"] or g["busy"] or len(parts) not in (5, 7):
            return
        try:
            angle, power, side, top, *place = [float(v) for v in parts[1:]]
        except ValueError:
            return
        if not all(math.isfinite(v) for v in (angle, power, side, top, *place)) or not 0.02 <= power <= 1 or math.hypot(side, top) > 1.01:
            return
        if place and g["hand"]:
            if not pool_spot(g["balls"], *place):
                self._tell_player(self._sock_of(uid), t["gc"], "Error: The white ball doesn't fit there.")
                return
            g["balls"][0] = place
        g["busy"] = True
        threading.Thread(target=self._pool_shot, args=(t, seat, (angle, power, side, top)), daemon=True).start()

    def _pool_shot(self, t, seat, shot):
        g = t["pool"]
        order = list(g["balls"])
        after, sunk, first, film = pool_shot(g["balls"], *shot)      # takes a moment, so without the lock
        with self.lock:
            g["busy"] = False
            g["shots"] += 1
            if t["state"] != "playing":
                return
            winner, g["note"] = pool_rules(g, seat, after, sunk, first)
            if winner is not None:
                g["balls"] = after
            t["film"] = {"order": order, "pictures": film}
            if winner is not None:
                self._end_match(t, winner=t["players"][winner],
                                why=g["note"] if winner == seat else f"{t['names'][t['players'][seat]]}: {g['note']}")
            else:
                self._send_table(t)
            t.pop("film", None)

    # --- snake ---------------------------------------------------------
    def _run_snake(self, t):
        """One thread for each game of snake. Every player's snake moves on its own board."""
        while self.running and t["id"] in self.tables:
            time.sleep(0.01)
            now = time.time()
            with self.lock:
                for uid, b in list(t["boards"].items()):
                    if not b["on"] or now < b["next"]:
                        continue
                    b["next"] = now + max(0.065, 0.15 - 0.0018 * len(b["cells"]))      # longer snakes are faster
                    if self._sock_of(uid) is not None:
                        snake_step(b)
                        self._send_snake(t, uid)

    def _send_snake(self, t, uid):
        b = t["boards"][uid]
        line = "SNAKE:" + json.dumps({"gid": t["id"], "u": uid, "cells": b["cells"], "food": b["food"], "on": b["on"], "best": b["best"]})
        for other in set(t["players"]) | t["watchers"]:
            s = self._sock_of(other)
            if s:
                self._tell_quietly(s, line)

    def _snake_action(self, t, uid, parts):
        b = t["boards"][uid]
        if parts[0] == "go" and not b["on"]:
            t["boards"][uid] = b = new_snake(b["best"])
            b.update(on=True, next=time.time() + 0.6)
            self._send_snake(t, uid)
        elif parts[0] == "turn" and len(parts) > 1 and b["on"]:
            snake_turn(b, parts[1])

    # --- asking one person to play ---------------------------------------
    def _invite_to_game(self, sock, game, query):
        """Right-click a name > Play: a game that only the people who were asked can join."""
        me = self.clients[sock]
        other_sock, other = self._find_user(query)
        if not other or other_sock is sock:
            self._tell(sock, "Usage: /game <game> <another user who is online>")
            return
        if game in GAME_NAMES:
            self._handle_game(sock, "/" + game, query)
            return
        mine = [t for t in self.tables.values() if t["owner"] == me["uid"] and t["state"] == "open" and t["game"] == game and me["uid"] in t["players"] and t["gc"] is None]
        t = mine[0] if mine else self._create_table(sock, game, only={other["uid"]})
        if not t:
            return
        if t["only"] is not None:
            t["only"].add(other["uid"])
        self._tell_quietly(other_sock, "INVITE:" + json.dumps({"gid": t["id"], "from": me["username"], "game": TABLE_GAMES[game][0], "table": True}))
        self._tell(sock, f"SYS_ALERT:** {TABLE_GAMES[game][0]} invitation sent to {other['username']} **")

    # --- things that belong to a group chat --------------------------------
    def _group_for(self, sock, d):
        """(ok, group) for something sent with a group chat's number. Without one it is for the whole room."""
        if not d.get("gc"):
            return True, None
        g = self.groups.get(d["gc"]) if isinstance(d["gc"], int) else None
        if g is None or self.clients[sock]["uid"] not in g["members"]:
            self._tell(sock, "Error: You are not in that group chat.")
            return False, None
        return True, g

    def _may_see(self, sock, mid):
        """Pictures, recordings and files from a group chat are only for its members."""
        gid = self.group_of.get(mid)
        return gid is None or (gid in self.groups and self.clients[sock]["uid"] in self.groups[gid]["members"])

    def _forget_group(self, g):
        self.groups.pop(g["id"], None)
        for t in [t for t in self.tables.values() if t["gc"] == g["id"]]:
            self._close_table(t, "The group chat is gone")
        for x in [x for x in self.games.values() if x.get("gc") == g["id"]]:
            self._end_game_locked(x, "left")
        for mid in [m for m, gid in self.group_of.items() if gid == g["id"]]:
            self.photos.pop(mid, None)
            self.voices.pop(mid, None)
        for fid in [f for f, i in self.shared_files.items() if self.group_of.get(i["mid"]) == g["id"]]:
            self.shared_files.pop(fid)

    def _send_to_group(self, g, line):
        for s, c in list(self.clients.items()):
            if c["uid"] in g["members"]:
                self._tell_quietly(s, line)

    # ------------------------------------------------------------------
    #  Lives and calls. A live is for the whole room, a call for one group chat or for two people
    # ------------------------------------------------------------------
    def _live_of(self, uid):
        """The live or call this person is in."""
        return next((g for g in self.lives.values() if uid in g["people"]), None)

    def _may_see_live(self, g, uid):
        if g["kind"] == "group":
            return g["gid"] in self.groups and uid in self.groups[g["gid"]]["members"]
        return g["kind"] == "room" or uid in g["pair"]

    def _clean_lives(self):
        """End what is over: nobody left, the speaker of a live gone, or nobody picked up."""
        here = {c["uid"] for c in self.clients.values()}
        for g in list(self.lives.values()):
            for uid in [u for u in g["people"] if u not in here or not self._may_see_live(g, u)]:
                self._leave_live(uid)
            if g["id"] in self.lives and g["bridge"] not in here:
                self._move_bridge(g, g["host"])
            if g["id"] not in self.lives or g["kind"] != "pair":
                continue
            if any(u not in here for u in g["pair"]):
                self._end_live(g)
            elif g["ringing"] and time.time() - g["since"] > CALL_SECONDS:
                self._end_live(g, "missed")

    def _live_lines(self):
        """What each person gets to know: only the lives and calls they could join."""
        here = {c["uid"]: c for c in self.clients.values()}
        out = []
        for g in self.lives.values():
            people = [{"uid": u, "name": here[u]["username"], "op": here[u]["is_op"], "talk": self._may(g, here[u], "talk"),
                       "show": self._may(g, here[u], "show"), "muted": here[u]["is_muted"], "hand": u in g["hands"], "cam_hand": u in g["cam_hands"],
                       "cam": u in g["cams"] and self._may(g, here[u], "show")} for u in g["people"] if u in here]
            d = {"id": g["id"], "kind": g["kind"], "gid": g["gid"], "host": g["host"], "people": people, "ringing": g["ringing"],
                 "title": g["title"], "voice_only": self.live_mode == "voice" or g["voice"], "name": here.get(g["host"], {}).get("username", g["name"]),
                 "pair": [{"uid": u, "name": here[u]["username"]} for u in g["pair"] if u in here]}
            out.append((g, d))
        return {uid: "LIVES:" + json.dumps([dict(d, via=self._way_to(g, uid, here)) if uid in g["people"] else d
                                            for g, d in out if self._may_see_live(g, uid)]) for uid in here}

    def _may(self, g, c, what):
        """Talk or show a camera. In a call everybody may, in a live only who got permission."""
        if what == "show" and (self.live_mode != "normal" or g["voice"]):
            return False
        return not c["is_muted"] and (g["kind"] != "room" or c["uid"] in g[what])

    # The sound and the video don't come through this computer. They go through the 'bridge': the computer of
    # whoever started it. The room only says who that is, and gives everybody a key for it.
    def _set_media(self, sock, payload, client_ip):
        """Where this member's computer can be reached. It is the same door as for shared files."""
        try:
            d = json.loads(payload)
            port, fp = int(d["port"]), str(d["fp"])
        except (ValueError, KeyError, TypeError):
            return
        if 0 < port < 65536 and re.fullmatch(r"[0-9a-f]{64}", fp):
            ip = get_lan_ip() if client_ip.startswith("127.") or client_ip == "::1" else client_ip
            with self.lock:
                self.clients[sock]["media"] = {"ip": ip, "port": port, "fp": fp}

    def _set_load(self, sock, payload):
        """What goes in and out of a bridge for each live there. Only the Host Console shows it."""
        try:
            found = {int(lid): tuple(min(10**11, max(0, int(n))) for n in (into, out)) for lid, (into, out) in json.loads(payload).items()}
        except (ValueError, TypeError, AttributeError, OverflowError):
            return
        with self.lock:
            for lid, load in found.items():
                g = self.lives.get(lid)
                if g and g["bridge"] == self.clients[sock]["uid"]:
                    g["load"] = load

    def _way_to(self, g, uid, here):
        bridge = here.get(g["bridge"])
        if not bridge or not bridge.get("media"):
            return None
        key = g["keys"].setdefault(uid, secrets.token_hex(16))
        return dict(bridge["media"], uid=g["bridge"], name=bridge["username"], epoch=g["epoch"], key=key)

    def _bridge_line(self, uid, here):
        """For a bridge: who may come in with which key, and who may talk or show their camera."""
        out = []
        for g in self.lives.values():
            if g["bridge"] == uid:
                there = [u for u in g["people"] if u in here]
                out.append({"id": g["id"], "epoch": g["epoch"], "report": 1, "keys": {g["keys"].setdefault(u, secrets.token_hex(16)): u for u in there},
                            "talk": [u for u in there if self._may(g, here[u], "talk")],
                            "cams": [u for u in there if u in g["cams"] and self._may(g, here[u], "show")]})
        return "BRIDGE:" + json.dumps(out)

    def _move_bridge(self, g, uid):
        g.update(bridge=uid, epoch=g["epoch"] + 1, keys={}, load=None)

    def _unreachable(self, g, uid, epoch):
        """Somebody can't get through to the bridge, nearly always because of a firewall there. Try another computer."""
        if epoch != g["epoch"] or uid == g["bridge"]:
            return                  # about an earlier bridge
        here = {c["uid"]: c for c in self.clients.values()}
        g["tried"].add(g["bridge"])
        host = next((u for u, c in here.items() if c["is_host"]), None) if self.helps else None
        after = next((u for u in ([uid] if g["kind"] != "room" else []) + [host] if u in here and u not in g["tried"] and here[u].get("media")), None)
        blocked, word = here.get(g["bridge"], {}).get("username", "?"), "live" if g["kind"] == "room" else "call"
        text = f"Nobody gets through to {blocked}'s computer, probably because its firewall blocks LAN-Link. "
        text += (f"The {word} now runs through {here[after]['username']}'s computer instead" if after else
                 f"{here[uid]['username']} can't hear or see the {word}")
        for u in g["people"]:
            sock = self._sock_of(u)
            if sock:
                self._tell_quietly(sock, f"SYS_ALERT:** {text} **")
        sock = self._sock_of(g["bridge"])
        if sock and g["bridge"] in g["people"]:
            self._tell_quietly(sock, "FIREWALL:" + json.dumps(word))
        if after:
            self._move_bridge(g, after)

    def _send_live(self):
        """Tell everybody, when something changed for them."""
        with self.lock:
            self._clean_lives()
            lines = self._live_lines()
            here = {c["uid"]: c for c in self.clients.values()}
            for sock, c in list(self.clients.items()):
                bridge = self._bridge_line(c["uid"], here)          # the bridge hears it first, so it expects the others
                if bridge != c.get("bridge_sent", "BRIDGE:[]"):
                    c["bridge_sent"] = bridge
                    self._tell_quietly(sock, bridge)
            for sock, c in list(self.clients.items()):
                line = lines[c["uid"]]
                if line != c.get("lives_sent", "LIVES:[]"):
                    c["lives_sent"] = line
                    self._tell_quietly(sock, line)

    def _end_live(self, g, why="over"):
        """A call between two people leaves a line in their private chat."""
        self.lives.pop(g["id"], None)
        if g["kind"] != "pair":
            return
        for uid in g["pair"]:
            other = next((c["username"] for c in self.clients.values() if c["uid"] in g["pair"] and c["uid"] != uid), None)
            sock = self._sock_of(uid)
            if other and sock:
                self._tell_quietly(sock, "CALL_END:" + json.dumps({"name": other, "why": why, "mine": uid == g["caller"],
                                                                  "secs": 0 if g["ringing"] else int(time.time() - g["since"])}))

    def _leave_live(self, uid):
        g = self._live_of(uid)
        if not g:
            return
        g["people"].remove(uid)
        for part in ("talk", "show", "hands", "cam_hands", "cams"):
            g[part].discard(uid)
        g["keys"].pop(uid, None)
        if g["kind"] == "pair":
            self._end_live(g, "missed" if g["ringing"] else "over")
        elif not g["people"] or g["kind"] == "room" and uid == g["host"]:
            self._end_live(g)
        elif uid == g["host"]:
            g["host"] = g["people"][0]          # a group call goes on without the person who started it
        if g["id"] in self.lives and uid == g["bridge"]:
            self._move_bridge(g, g["host"])

    def _handle_lives(self, sock, arg):
        """What the host allows in the whole room, to keep the load down."""
        if not self.clients[sock]["is_host"]:
            self._tell(sock, "Error: Only the host can do that.")
            return
        do, _, number = arg.lower().partition(" ")
        number = number.strip().lstrip("#")
        if do in ("optimise", "optimize", "video", "shutdown") and number.isdecimal() and len(number) < 10:
            self._handle_one_live(sock, do, int(number))
            return
        if do not in LIVE_MODES and do != "end" or number:
            self._tell(sock, "Usage: /lives <normal | voice | off | end>  or  /lives <optimise | video | shutdown> <number>")
            return
        with self.lock:
            if do in ("off", "end"):
                for g in list(self.lives.values()):
                    self._end_live(g)
            if do == "end":
                text = "ended all lives and calls"
            elif do == self.live_mode:
                return
            else:
                self.live_mode = do
                for g in self.lives.values():         # nobody's camera comes back by itself later
                    g["cams"].clear()
                    g["cam_hands"].clear()
                text = {"normal": "turned lives and calls on, with video", "voice": "set lives and calls to voice only",
                        "off": "turned lives and calls off"}[do]
            self._send_live()
            self._broadcast(f"SYS_ALERT:** {self.clients[sock]['username']} {text} **\n")

    def _handle_one_live(self, sock, do, lid):
        """The host picks one live or call that takes too much. Everybody in it hears why it changes."""
        with self.lock:
            g = self.lives.get(lid)
            if not g:
                self._tell(sock, f"Error: Live or call {lid} is over.")
                return
            what = "this call" if g["kind"] != "room" else f"the live '{g['title']}'" if g["title"] else f"{g['name']}'s live"
            if do == "shutdown":
                text = f"The host is shutting down {what}"
            elif g["voice"] == (do != "video"):
                return
            else:
                text = f"The host allows video again in {what}" if do == "video" else f"The host has optimised {what}: no video, only voice"
            for uid in {*g["people"], *g["pair"]}:
                s = self._sock_of(uid)
                if s:
                    self._tell_quietly(s, f"SYS_ALERT:** {text} **")
            if do == "shutdown":
                self._end_live(g)
            else:
                g["voice"] = do != "video"
                g["cams"].clear()               # nobody's camera comes back by itself later
                g["cam_hands"].clear()
            self._send_live()

    def _start_live(self, sock, kind, gid, who, title=""):
        me = self.clients[sock]
        uid, pair = me["uid"], set()
        if self.live_mode == "off":
            self._tell(sock, "Error: The host has turned lives and calls off.")
            return
        if not self._can(sock, "live" if kind == "room" else "calls"):
            self._tell(sock, "Error: The host has not allowed you to " + ("start a live." if kind == "room" else "call people."))
            return
        if me["is_muted"]:
            self._tell(sock, "Error: You are currently muted by an operator.")
            return
        if kind == "group":
            if gid not in self.groups or uid not in self.groups[gid]["members"]:
                self._tell(sock, "Error: You are not in that group chat.")
                return
            there = next((g for g in self.lives.values() if g["kind"] == "group" and g["gid"] == gid), None)
        elif kind == "pair":
            if who == uid or self._sock_of(who) is None:
                self._tell(sock, "Error: That person is not online.")
                return
            pair = {uid, who}
            there = next((g for g in self.lives.values() if g["pair"] == pair), None)
        else:
            there = None
        if there:                # both called at the same moment, or the call is on already
            self._join_live(there, uid)
            return
        self._leave_live(uid)
        self.live_count += 1
        self.lives[self.live_count] = {"id": self.live_count, "kind": kind, "gid": gid if kind == "group" else 0, "pair": pair, "host": uid, "caller": uid,
                                       "name": me["username"], "title": self._censor(" ".join(title.split())[:40]).strip(),
                                       "people": [uid], "talk": {uid}, "show": {uid}, "hands": set(), "cam_hands": set(), "cams": set(),
                                       "bridge": uid, "epoch": 1, "keys": {}, "tried": set(), "voice": False, "load": None,
                                       "ringing": kind == "pair", "since": time.time()}
        if kind == "group":
            self._group_line(self.groups[gid], f"📞 {me['username']} started a call. Press Join call to take part")

    def _join_live(self, g, uid):
        if uid in g["people"]:
            return
        self._leave_live(uid)
        g["people"].append(uid)
        if g["ringing"]:
            g["ringing"], g["since"] = False, time.time()

    def _handle_live(self, sock, payload):
        try:
            d = json.loads(payload)
            do, who, gid, kind = str(d["do"]), int(d.get("uid", 0)), int(d.get("gid", 0)), str(d.get("kind", "room"))
            lid = int(d.get("id", 0))
        except (ValueError, KeyError, TypeError, AttributeError):
            return
        with self.lock:
            me = self.clients.get(sock)
            if me is None:
                return
            uid, asked = me["uid"], self.lives.get(lid)
            if asked and not self._may_see_live(asked, uid):
                asked = None
            g = self._live_of(uid)
            in_charge = bool(g) and g["kind"] == "room" and (uid == g["host"] or me["is_op"])        # they say yes or no to requests
            part, hands = ("show", "cam_hands") if d.get("what") == "cam" else ("talk", "hands")
            if do == "start":
                if kind in ("room", "group", "pair"):
                    self._start_live(sock, kind, gid, who, str(d.get("title", "")))
            elif do == "join":
                if asked:
                    self._join_live(asked, uid)
                else:
                    self._tell(sock, "SYS_ALERT:** That live or call is over **")
            elif do == "decline":
                if asked and asked["ringing"] and uid not in asked["people"]:
                    self._end_live(asked, "declined")
            elif do == "end":
                if asked and asked["kind"] == "room" and (me["is_host"] or uid == asked["host"]):
                    self._end_live(asked)
            elif not g:
                return
            elif do == "leave":
                self._leave_live(uid)
            elif do == "cam":
                if d.get("on") and self._may(g, me, "show"):
                    g["cams"].add(uid)
                else:
                    g["cams"].discard(uid)
            elif do == "unreachable":
                self._unreachable(g, uid, d.get("epoch"))
            elif g["kind"] != "room":
                return                        # nobody has to ask in a call
            elif do == "allow" and who in g["people"] and in_charge:
                if any(c["uid"] == who and c["is_muted"] for c in self.clients.values()):
                    self._tell(sock, "Error: That person is muted in the whole room. Unmute them there first.")
                    return
                g[part].add(who)
                g[hands].discard(who)
            elif do == "stop" and in_charge and (who != g["host"] or uid == who):
                g[part].discard(who)
                g[hands].discard(who)
                if part == "show":
                    g["cams"].discard(who)
            elif do == "ask" and part == "show" and (self.live_mode != "normal" or g["voice"]):
                self._tell(sock, "Error: The host has set this to voice only.")
            elif do == "ask" and uid not in g[part] and not me["is_muted"]:
                g[hands] ^= {uid}
            self._send_live()

    # ------------------------------------------------------------------
    #  Group chats. They live only as long as the room is open.
    # ------------------------------------------------------------------
    def _handle_group(self, sock, payload):
        try:
            d = json.loads(payload)
            do, gid, text = d["do"], int(d.get("gid", 0)), re.sub(r"[\x00-\x09\x0b-\x1f\x7f]", " ", str(d.get("text", ""))).strip()
            people = [int(u) for u in d.get("to", [])][:100]
        except (ValueError, KeyError, TypeError, AttributeError):
            return
        me = self.clients[sock]
        uid = me["uid"]
        with self.lock:
            g = self.groups.get(gid)
            if me["is_muted"] and do in ("new", "say", "invite", "game"):
                self._tell(sock, "Error: You are currently muted by an operator.")
                return
            if do == "new":
                if not self._can(sock, "groups"):
                    self._tell(sock, "Error: The host has not allowed you to make group chats.")
                    return
                if not text or not self._may_talk(sock):
                    return
                online = {c["uid"] for c in self.clients.values()}
                for old in [i for i, x in self.groups.items() if not x["members"] & online]:
                    self._forget_group(self.groups[old])
                if len(self.groups) >= 50:
                    self._tell(sock, "Error: There are too many group chats in this room.")
                    return
                gid = self.next_group_id
                self.next_group_id += 1
                g = self.groups[gid] = {"id": gid, "owner": uid, "name": self._censor(" ".join(text.split())[:40]), "members": {uid}, "invited": set(),
                                        "log": collections.deque(maxlen=200)}
                self._tell(sock, "GROUP_LOG:" + json.dumps({"gid": gid, "log": [], "show": True}))
                self._send_groups([uid])
                self._invite_to_group(g, me, people)
                return
            if g is None:
                self._tell(sock, "Error: That group chat no longer exists.")
                return
            if do == "join" and uid in g["invited"]:
                g["invited"].discard(uid)
                g["members"].add(uid)
                self._tell(sock, "GROUP_LOG:" + json.dumps({"gid": gid, "log": self._group_log(g), "show": True}))
                self._send_groups(g["members"])
                self._group_line(g, f"{me['username']} joined")
            elif do == "no":
                g["invited"].discard(uid)
            elif uid not in g["members"]:
                self._tell(sock, "Error: You are not in that group chat.")
            elif do == "say" and text and self._may_talk(sock):
                self._post(sock, text[:MAX_MESSAGE_LEN], group=g)
            elif do == "invite" and self._may_talk(sock):
                self._invite_to_group(g, me, people)
            elif do == "game" and d.get("game") in TABLE_GAMES:
                if not self._can(sock, "games"):
                    self._tell_player(sock, gid, "Error: The host has not allowed you to start games.")
                elif self._may_talk(sock):
                    self._create_table(sock, d["game"], group=g)
            elif do == "leave":
                self._leave_group(g, uid, me["username"])
            elif do == "del":
                self._delete_in_group(sock, g, d.get("id"))

    def _delete_in_group(self, sock, g, mid):
        """Your own message; any message for operators, the host and whoever made the group."""
        m = next((m for m in g["log"] if m["kind"] != "sys" and m["id"] == mid), None)
        uid = self.clients[sock]["uid"]
        if not m:
            return
        if uid not in (m["uid"], g["owner"]) and not self._can(sock, "moderate"):
            self._tell(sock, "Error: You can only delete your own messages.")
            return
        g["log"] = collections.deque((x for x in g["log"] if x is not m), maxlen=200)
        self.voices.pop(mid, None)
        self.photos.pop(mid, None)
        if m.get("file"):
            self.shared_files.pop(m["file"]["fid"], None)
        self._send_to_group(g, "GROUP_DEL:" + json.dumps({"gid": g["id"], "id": mid}))

    def _group_line(self, g, text):
        entry = {"id": 0, "kind": "sys", "uid": 0, "user": "", "text": text}
        g["log"].append(entry)
        self._send_to_group(g, "GROUP_MSG:" + json.dumps({"gid": g["id"], "m": entry}))

    def _group_log(self, g):
        return [m if m["kind"] == "sys" else self._public_message(m) for m in g["log"]]

    def _invite_to_group(self, g, me, people):
        asked = []
        for s, c in list(self.clients.items()):
            if c["uid"] in people and c["uid"] not in g["members"]:
                g["invited"].add(c["uid"])
                asked.append(c["username"])
                self._tell_quietly(s, "GROUP_INVITE:" + json.dumps({"gid": g["id"], "name": g["name"], "from": me["username"]}))
        if asked:
            self._group_line(g, f"{me['username']} invited {', '.join(asked)}")

    def _leave_group_games(self, gid, uid):
        """Without the group chat, its games are gone too."""
        for t in [t for t in self.tables.values() if t["gc"] == gid]:
            if uid in t["players"]:
                self._leave_table(t, uid, "left the group chat")
            elif uid in t["watchers"]:
                t["watchers"].discard(uid)
            else:
                continue
            s = self._sock_of(uid)
            if s:
                self._tell_quietly(s, "TABLE:" + json.dumps({"gid": t["id"], "game": t["game"], "closed": True}))
        for x in [x for x in self.games.values() if x.get("gc") == gid and uid in (x["x"], x["o"])]:
            self._end_game_locked(x, "left")

    def _leave_group(self, g, uid, name):
        self._leave_group_games(g["id"], uid)
        g["members"].discard(uid)
        g["invited"].discard(uid)
        if not g["members"]:
            self._forget_group(g)
        else:
            self._group_line(g, f"{name} left")
        self._send_groups(g["members"] | {uid})

    def _send_groups(self, uids, logs=False):
        """Tell these people which group chats they are in."""
        for s, c in list(self.clients.items()):
            if c["uid"] in uids:
                mine = [g for g in self.groups.values() if c["uid"] in g["members"]]
                self._tell_quietly(s, "GROUPS:" + json.dumps([{"gid": g["id"], "name": g["name"], "owner": g["owner"], "members": sorted(g["members"])} for g in mine]))
                if logs:
                    for g in mine:
                        self._tell_quietly(s, "GROUP_LOG:" + json.dumps({"gid": g["id"], "log": self._group_log(g)}))

    def _tell_quietly(self, sock, line):
        try:
            self._tell(sock, line)
        except OSError:
            pass

    # ------------------------------------------------------------------
    #  Draw and guess
    # ------------------------------------------------------------------
    def _sketch_state(self, uid):
        """What one member may know about the game. Only the artist gets the word."""
        g = self.sketch
        if not g:
            return "SKETCH:null"
        out = {"phase": g["phase"], "artist": g["name"], "you_draw": uid == g["drawer"], "left": max(0, g["ends"] - time.time()),
               "hint": " ".join("_" if c != " " else "/" for c in g["word"]), "round": g["round"], "rounds": len(g["order"])}
        if uid == g["drawer"] and g["phase"] == "draw":
            out["word"] = g["word"]
        return "SKETCH:" + json.dumps(out)

    def _send_sketch(self):
        for s, c in list(self.clients.items()):
            try:
                self._tell(s, self._sketch_state(c["uid"]))
            except OSError:
                pass

    def _next_sketch_round(self):
        g = self.sketch
        while g["round"] < len(g["order"]):
            uid = g["order"][g["round"]]
            g["round"] += 1
            s = self._sock_of(uid)
            if s is None:
                continue
            word = secrets.choice([w for w in SKETCH_WORDS if w not in g["used"]] or SKETCH_WORDS)
            g["used"].add(word)
            g.update(phase="draw", drawer=uid, name=self.clients[s]["username"], word=word, guessed=set(),
                     ends=time.time() + SKETCH_SECONDS)
            self.strokes.clear()
            self.board_texts.clear()
            self.stroke_points = 0
            self._broadcast("DRAW_CLEAR\n")
            self._send_sketch()
            return
        self._stop_sketch("The drawing game is over")

    def _end_sketch_round(self, why):
        g = self.sketch
        self._broadcast(f"SYS_GAME:** 🎨 The word was '{g['word']}' ({why}) **\n")
        g.update(phase="break", ends=time.time() + 5)
        self._send_sketch()

    def _stop_sketch(self, why):
        self.sketch = None
        self._send_sketch()
        self._broadcast(f"SYS_GAME:** 🎨 {why} **\n")

    def _sketch_guess(self, sock, text):
        """Check a chat line against the secret word. True when the line must not be shown."""
        g = self.sketch
        if not g or g["phase"] != "draw":
            return False
        flat = lambda s: " ".join(re.findall(r"\w+", s.lower()))
        if not re.search(rf"\b{re.escape(g['word'])}\b", flat(text)):
            return False
        me = self.clients[sock]
        if me["uid"] == g["drawer"] or me["uid"] in g["guessed"]:
            self._tell(sock, "Error: Don't give the word away! Your message was not sent.")
            return True
        with self.lock:
            g["guessed"].add(me["uid"])
            artist = self._sock_of(g["drawer"])
            self._broadcast(f"SYS_GAME:** 🎨 {me['username']} guessed the word! **\n")
            waiting = [c for s, c in self.clients.items() if s is not artist and c["uid"] not in g["guessed"] and not c["is_muted"]]
            if not waiting:
                self._end_sketch_round("everyone got it")
        return True

    def _handle_v31_command(self, sock, username, cmd, arg):
        me = self.clients[sock]
        admin = self._is_admin(sock)
        word, _, rest = arg.partition(" ")
        word, rest = word.lower(), rest.strip()

        if cmd == "/sketch":
            with self.lock:
                if word == "stop" and self.sketch:
                    if me["uid"] == self.sketch["by"] or admin:
                        self._stop_sketch(f"{username} stopped the drawing game")
                    else:
                        self._tell(sock, "Error: Only the person who started the game or an operator can stop it.")
                elif word == "stop" or self.sketch:
                    self._tell(sock, "Error: " + ("A drawing game is already running." if self.sketch else "No drawing game is running."))
                elif not self.board_on:
                    self._tell(sock, "Error: Draw and guess needs the whiteboard, and it is turned off.")
                elif word and not (word.isdecimal() and 1 <= int(word) <= 3):
                    self._tell(sock, "Usage: /sketch or /sketch <1-3 turns each>, and /sketch stop")
                else:
                    players = [c["uid"] for c in self.clients.values() if not c["is_muted"]]
                    if len(players) < 2:
                        self._tell(sock, "Error: Draw and guess needs at least 2 people.")
                        return True
                    secrets.SystemRandom().shuffle(players)
                    self.sketch = {"by": me["uid"], "order": players * int(word or 1), "round": 0, "used": set(),
                                   "phase": "break", "drawer": None, "name": "", "word": "", "ends": 0}
                    self._broadcast(f"SYS_GAME:** 🎨 {username} started draw and guess! Type your guesses in the chat. "
                                    "Everyone online gets a turn to draw **\n")
                    self._next_sketch_round()

        elif cmd in ("/game", "/table_join", "/table_watch", "/table_leave", "/table_do"):
            self._handle_table(sock, cmd, arg)

        elif cmd == "/todo":
            with self.lock:
                item = next((t for t in self.todos if rest.isdecimal() and t["id"] == int(rest)), None)
                if word == "add" and rest and len(self.todos) < 100:
                    self.todos.append({"id": self.next_todo_id, "text": self._censor(rest[:200]), "done": False, "by": username})
                    self.next_todo_id += 1
                elif word == "done" and item:
                    item["done"] = not item["done"]
                elif word == "remove" and item:
                    self.todos.remove(item)
                elif word == "clear" and admin:
                    self.todos.clear()
                else:
                    self._tell(sock, "Usage: /todo to open the list, /todo add <text>, /todo done <number>, "
                                     "/todo remove <number> or /todo clear (operators). The list holds 100 items.")
                    return True
                self._broadcast(self._todo_line())

        elif cmd == "/timer":
            m = re.fullmatch(r"(\d{1,5})\s*([smh]?)(?:\s+(.+))?", arg)
            with self.lock:
                if word == "stop":
                    if self.timer and (admin or self.timer["by"] == me["uid"]):
                        self.timer = None
                        self._broadcast("TIMER:null\n")
                    else:
                        self._tell(sock, "Error: There is no timer that you can stop.")
                elif self.timer:
                    self._tell(sock, "Error: A timer is already running. Stop it first with /timer stop.")
                elif m and 0 < int(m.group(1)) * SECONDS_IN[m.group(2)] <= 86400:
                    self.timer = {"by": me["uid"], "label": self._censor((m.group(3) or "Timer")[:80]),
                                  "ends": time.time() + int(m.group(1)) * SECONDS_IN[m.group(2)]}
                    self._broadcast(self._timer_line())
                    self._broadcast(f"SYS_ALERT:** {username} started a timer: {self.timer['label']} **\n")
                else:
                    self._tell(sock, "Usage: /timer 5m Pizza is ready   (s, m or h, up to 24h), or /timer stop")

        elif cmd == "/nudge":
            other_sock, other = self._find_user(arg)
            if not other or other_sock is sock:
                self._tell(sock, "Usage: /nudge <another user who is online>")
            elif time.time() - me.get("last_nudge", 0) < 15:
                self._tell(sock, "Error: You can nudge someone once every 15 seconds.")
            else:
                me["last_nudge"] = time.time()
                self._tell(other_sock, f"NUDGE:{username}")
                self._tell(sock, f"SYS_ALERT:** You nudged {other['username']} **")

        elif cmd == "/color":
            if word in NAME_COLOURS or word == "auto":
                me["colour"] = "" if word == "auto" else word
                self._tell(sock, f"SYS_ALERT:** Your name colour is now {word} **")
            else:
                self._tell(sock, "Usage: /color <" + " | ".join(NAME_COLOURS) + " | auto>")
        else:
            return False
        return True

    def _command_list(self, is_admin):
        """The /clist (or /help) text. Lines are 'command - what it does'."""
        text = "[General Commands]\n" + GENERAL_COMMANDS.strip("\n")
        if is_admin:
            text += "\n[Operator Commands]\n" + OPERATOR_COMMANDS.strip("\n")
        return text + "\n[End Of Command List]\n"

    def _welcome_text(self, username):
        lines = [f"Welcome to '{self.room_name}', {username}!"]
        if self.motd:
            lines.append(f"SYS_ALERT:** {self.motd} **")
        lines.append("Type /help to see every command. Right-click a message or a name for more options.")
        return "\n".join(lines) + "\n"

    def _is_admin(self, sock):
        info = self.clients.get(sock, {})
        return info.get("is_host", False) or info.get("is_op", False)

    def _handle_client(self, raw_sock, addr):
        """In an encrypted room, encrypt the connection first; nothing is readable before this succeeds."""
        if not self.encrypted:
            self._handle_client_secure(ClientLink(raw_sock), addr)
            return
        try:
            raw_sock.settimeout(HANDSHAKE_TIMEOUT)
            sock = secure_server_handshake(raw_sock, self.identity)
            raw_sock.settimeout(None)
        except Exception:
            try:
                raw_sock.close()
            except OSError:
                pass
            return
        self._handle_client_secure(ClientLink(sock), addr)

    def _handle_client_secure(self, sock, addr):
        client_ip = addr[0]
        if client_ip.startswith("::ffff:"):
            client_ip = client_ip[7:]

        sock.local = client_ip.startswith("127.") or client_ip == "::1"
        if self.is_locked:
            sock.sendall(b"REJECT:Room is currently locked by the host.\n")
            sock.close()
            return

        # The host cannot be locked out of their own room by a remembered ban.
        host_arriving = self.host_socket is None and client_ip == "127.0.0.1"
        if not host_arriving and any(rec["ip"] == client_ip for rec in self.banned_records):
            sock.sendall(b"REJECT:You are banned from this room.\n")
            sock.close()
            return

        with self.lock:
            fails = [t for t in self.failed_logins.get(client_ip, []) if time.time() - t < 300]
            self.failed_logins[client_ip] = fails
        if len(fails) >= 6:
            sock.sendall(b"REJECT:Too many wrong passwords. Try again in 5 minutes.\n")
            sock.close()
            return

        username = None
        is_host_client = False
        user_email = "Guest (Unverified)"
        was_member = False
        try:
            sock.settimeout(180)      # nobody can hold a half-finished login open forever
            sock.sendall(b"ROOM_NAME:")
            submitted_room = sock.recv(1024).decode("utf-8").strip()
            if submitted_room != self.room_name:
                sock.sendall(b"REJECT:Wrong room name\n")
                return

            sock.sendall(b"ROOM_VERSION:")
            submitted_version = sock.recv(1024).decode("utf-8").strip()
            if submitted_version != PROTOCOL:
                sock.sendall(f"REJECT:Version mismatch! Host is running {PROTOCOL}, but you are running {submitted_version}.\n".encode("utf-8"))
                return

            sock.sendall(b"ROOM_PASSWORD:")
            submitted_pw = sock.recv(1024).decode("utf-8").strip()
            if not hmac.compare_digest(submitted_pw.encode("utf-8"), self.password.strip().encode("utf-8")):
                fails.append(time.time())
                sock.sendall(b"REJECT:Wrong password\n")
                return

            if self.is_verified:
                sock.sendall(b"NEED_EMAIL:")
                user_email = sock.recv(1024).decode("utf-8").strip().lower()

                if not user_email or user_email.startswith("guest"):
                    sock.sendall(b"REJECT:This server requires a verified email address.\n")
                    return

                if any(rec["email"] and rec["email"] == user_email for rec in self.banned_records):
                    sock.sendall(b"REJECT:Your email is banned from this room.\n")
                    return

                if self.domain_restriction:
                    # "school.com" and "@school.com" allow that domain; "sam@school.com" allows one person.
                    rule = self.domain_restriction
                    allowed = (user_email == rule) if "@" in rule[1:] else user_email.endswith("@" + rule.lstrip("@"))
                    if not allowed:
                        sock.sendall(f"REJECT:Email must match restriction '{self.domain_restriction}'\n".encode("utf-8"))
                        return

                code = f"{secrets.randbelow(1_000_000):06d}"
                try:
                    send_verification_email(self.smtp_sender, self.smtp_password, user_email, code, subject_prefix=self.room_name)
                except Exception as e:
                    sock.sendall(f"REJECT:Failed to send verification email ({e})\n".encode("utf-8"))
                    return

                sock.sendall(b"NEED_CODE:")
                submitted_code = sock.recv(1024).decode("utf-8").strip()
                if submitted_code != code:
                    sock.sendall(b"REJECT:Invalid 2FA verification code\n")
                    return
            else:
                sock.sendall(b"NEED_EMAIL:")
                recv_email = sock.recv(1024).decode("utf-8").strip()
                if recv_email:
                    user_email = recv_email

            sock.sendall(b"OK:Enter your username: ")
            username, _, old_token = sock.recv(1024).decode("utf-8").rstrip("\r\n").partition("\t")
            username = clean_username(username) or f"user_{addr[1]}"

            if not host_arriving and any(rec["username"] == username.lower() for rec in self.banned_records):
                sock.sendall(b"REJECT:Your username is banned from this room.\n")
                return
            sock.settimeout(None)

            with self.lock:
                # Someone coming back after a dropped connection replaces their old, dead connection.
                for old in [o for o, c in self.clients.items() if old_token and c["token"] == old_token]:
                    old.superseded = True
                    self._cleanup_disconnected_client_locked(old)
                    old.close()
                back = self.sessions.pop(old_token, None) if old_token else None

                # The host always connects from this computer, so nobody else can take that place.
                if self.host_socket is None and client_ip == "127.0.0.1":
                    self.host_socket = sock
                    is_host_client = True
                if self.max_users and len(self.clients) >= self.max_users and not is_host_client:
                    sock.sendall(b"REJECT:The room is full.\n")
                    return

                taken = {c["username"].lower() for c in self.clients.values()}
                wanted, n = username, 2
                while username.lower() in taken:
                    username, n = f"{wanted}_{n}", n + 1

                should_mute = back["is_muted"] if back else (self.join_muted and not is_host_client)
                uid = back["uid"] if back else self.next_uid
                if not back:
                    self.next_uid += 1
                token = secrets.token_hex(16)
                self._tell(sock, "JOINED:" + json.dumps({"username": username, "uid": uid, "room": self.room_name, "token": token}))
                sock.sendall(self._welcome_text(username).encode("utf-8"))
                if self.history_size:
                    for m in list(self.messages.values())[-self.history_size:]:
                        self._tell(sock, "MSG:" + json.dumps(dict(self._public_message(m), old=True)))
                if self.pinned:
                    self._tell(sock, "PIN:" + json.dumps(self.pinned))
                sock.sendall(self._todo_line().encode("utf-8"))
                sock.sendall(self._timer_line().encode("utf-8"))
                if self.sketch:
                    self._tell(sock, self._sketch_state(uid))
                if should_mute:
                    sock.sendall(b"SYS_ALERT:** You are currently muted in this room. **\n")

                # Leaving and joining again doesn't take warnings away
                mark = next((m for m in reversed(self.marks) if m["uid"] == uid or m["name"] == wanted.lower()
                             or m["ip"] == client_ip != "127.0.0.1"), None) if not is_host_client else None
                rights = back["rights"] if back else {}        # what the host chose for just this person
                if mark:
                    self.marks.remove(mark)
                    if mark["board"] is False:
                        rights["board"] = False
                self.clients[sock] = {
                    "username": username,
                    "email": user_email,
                    "ip": client_ip,
                    "is_host": is_host_client,
                    "is_op": is_host_client or bool(back and back["is_op"]),
                    "is_muted": should_mute,
                    "is_afk": False,
                    "status": back["status"] if back else "",
                    "uid": uid,
                    "token": token,
                    "sent_times": [],
                    "last_post": 0,
                    "colour": back["colour"] if back else "",
                    "rights": rights,
                    "warns": mark["warns"] if mark else 0,
                    "move_timer": True,
                }
                was_member = True
                sock.sendall(self._users_line().encode("utf-8"))
                self._resend_tables(uid)
                self._send_groups([uid], logs=True)

            verb = "reconnected to" if back else "joined"
            self._broadcast(f"SYS_JOIN:** {username} {verb} the room **\n", exclude=sock)

            f_in = sock.makefile('r', encoding='utf-8', errors='ignore')
            while True:
                line = f_in.readline(MAX_LINE_LEN)
                if not line or not self.running or (len(line) >= MAX_LINE_LEN and not line.endswith("\n")):
                    break
                sock.last_seen = time.time()
                if not sock.local:
                    TRAFFIC.count("chat", False, len(line))

                text = line.strip()
                if not text:
                    continue
                username = self.clients[sock]["username"]     # may have changed with /nick

                # Background traffic from the app itself. It must not end someone's AFK.
                if text.startswith("PING:"):
                    self._tell(sock, "PONG:" + text[5:25])
                    continue
                if text.startswith("PAD:"):
                    self._move_bat(sock, text[4:])
                    continue
                if text.startswith("MEDIA_AT:"):
                    self._set_media(sock, text[9:], client_ip)
                    continue
                if text.startswith("LIVE_LOAD:"):
                    self._set_load(sock, text[10:])
                    continue
                if text == "FILES_GET":
                    self._send_files(sock)
                    continue
                if text.startswith("GAMETIMER:"):
                    self.clients[sock]["move_timer"] = text[10:] != "0"
                    continue
                if text == "TYPING":
                    if not self.clients[sock]["is_muted"]:
                        self._broadcast(f"TYPING:{username}\n", exclude=sock)
                    continue
                if text.startswith("VOICE_GET:"):
                    self._send_voice(sock, text[10:])
                    continue
                if text.startswith("PHOTO_GET:"):
                    self._send_photo(sock, text[10:])
                    continue
                if text == "DRAW_SYNC":
                    with self.lock:
                        sock.sendall(b"DRAW_CLEAR\n")
                        for _, stroke in self.strokes:
                            sock.sendall(stroke.encode("utf-8"))
                        for d in self.board_texts.values():
                            self._tell(sock, "BTEXT:" + json.dumps(d))
                    continue

                if text == "/afk":
                    with self.lock:
                        is_afk = not self.clients[sock].get("is_afk", False)
                        self.clients[sock]["is_afk"] = is_afk
                    status_str = "are now AFK" if is_afk else "are no longer AFK"
                    sock.sendall(f"SYS_ALERT:** You {status_str} **\n".encode("utf-8"))
                    continue

                with self.lock:
                    if self.clients[sock].get("is_afk"):
                        self.clients[sock]["is_afk"] = False
                        sock.sendall(b"SYS_ALERT:** You are no longer AFK **\n")

                if text.startswith("/eject_level"):
                    parts = text.split(" ", 1)
                    if len(parts) == 2 and parts[1].strip() in ("0", "1", "2", "3"):
                        lvl = parts[1].strip()
                        sock.sendall(f"EJECT_LEVEL_SET:{lvl}\n".encode("utf-8"))
                        sock.sendall(f"SYS_ALERT:** Eject level successfully updated to {lvl} **\n".encode("utf-8"))
                    else:
                        sock.sendall(b"Usage: /eject_level <0 | 1 | 2 | 3>\n")
                    continue

                if text.startswith("EJECT_BROADCAST:"):
                    parts = text.split(":", 2)
                    if parts[1].strip() not in ("1", "2", "3"):
                        continue
                    lvl_val = int(parts[1].strip())
                    ej_time = parts[2].strip() if len(parts) > 2 else time.strftime("%H:%M:%S")

                    sock_info = self.clients.get(sock, {})
                    show_filter = sock_info.get("show_ejection_level", 1)

                    should_show = False
                    if show_filter == 1 and lvl_val in (1, 2, 3):
                        should_show = True
                    elif show_filter == 2 and lvl_val in (2, 3):
                        should_show = True
                    elif show_filter == 3 and lvl_val == 3:
                        should_show = True

                    if should_show:
                        self._broadcast(f"SYS_ALERT:** [{ej_time}] {username} has ejected: Level {lvl_val} ejection **\n")
                    continue

                if self.clients[sock]["is_muted"] and not text.startswith(("/quit", "/who", "/realname", "/ip", "/files", "/download", "/clear", "/server", "/msg", "/clist", "/eject_level", "/show_ejection_level", "/afk", "/status", "/info", "/export", "/help", "/uptime", "/unshare", "/ttt_quit", "/table_", "GC:", "LIVE:")):
                    if not text.startswith("DRAW:"):
                        sock.sendall(b"Error: You are currently muted by an operator.\n")
                    continue

                if self._blocked(sock, text):
                    continue
                if text.startswith("SAY:"):
                    self._handle_say(sock, text[4:])
                    continue
                if text.startswith("LIVE:"):
                    self._handle_live(sock, text[5:])
                    continue
                if text.startswith("BTEXT:"):
                    self._handle_board_text(sock, text[6:])
                    continue
                if text.startswith("GC:"):
                    self._handle_group(sock, text[3:])
                    continue
                if text.startswith("PHOTO:"):
                    self._handle_photo(sock, text[6:])
                    continue
                if text.startswith("VOICE:"):
                    self._handle_voice(sock, text[6:])
                    continue
                if text.startswith("DRAW:"):
                    self._handle_draw(sock, text[5:])
                    continue
                if text.startswith("__SHARE__:"):
                    self._handle_share(sock, text[10:], client_ip)
                    continue
                if text.startswith("/") and self._handle_v3_command(sock, username, text):
                    continue

                if text in ("/clear", "/clearchat"):
                    self._tell(sock, "CLEAR_CHAT_TRIGGER")
                    continue

                if text.startswith(("/clist", "/help")):
                    sock.sendall(self._command_list(self._is_admin(sock)).encode("utf-8"))
                    continue

                if text.startswith("/show_ejection_level"):
                    parts = text.split(" ", 1)
                    if len(parts) == 2 and parts[1].strip() in ("0", "1", "2", "3"):
                        show_val = int(parts[1].strip())
                        with self.lock:
                            if sock in self.clients:
                                self.clients[sock]["show_ejection_level"] = show_val
                        sock.sendall(f"SYS_ALERT:** Eject level show filter updated to {show_val} **\n".encode("utf-8"))
                    else:
                        sock.sendall(b"Usage: /show_ejection_level <0 | 1 | 2 | 3>\n")
                    continue

                if text.startswith("/op_password_what"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /op_password_what.\n")
                        continue
                    pw_str = self.op_password if self.op_password.lower() != "no" else "(Disabled / 'no')"
                    sock.sendall(f"[Operator Info] Current Operator Password: '{pw_str}'\n".encode("utf-8"))
                    continue

                if text.startswith("/op_password"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /op_password.\n")
                        continue
                    parts = text.split(" ", 1)
                    if len(parts) < 2:
                        sock.sendall(b"Usage: /op_password <password | no>\n")
                        continue

                    new_pw = parts[1].strip()
                    self.op_password = new_pw
                    if new_pw.lower() == "no":
                        self._tell(sock, "SYS_ALERT:** You disabled /opme passwords **")
                    else:
                        sock.sendall(f"Operator password set. Users can now become OP using /opme {new_pw}\n".encode("utf-8"))
                    continue

                if text.startswith("/opme"):
                    parts = text.split(" ", 1)
                    if len(parts) < 2:
                        sock.sendall(b"Usage: /opme <password>\n")
                        continue

                    attempt = parts[1].strip()
                    if self.op_password.lower() == "no":
                        sock.sendall(b"Error: Operator passwords are currently disabled.\n")
                        continue

                    if hmac.compare_digest(attempt.encode("utf-8"), self.op_password.encode("utf-8")):
                        with self.lock:
                            self.clients[sock]["is_op"] = True
                        self._broadcast(f"SYS_ALERT:** {username} has successfully authenticated as an Operator **\n")
                    else:
                        time.sleep(1)     # slows down guessing
                        sock.sendall(b"Error: Incorrect operator password.\n")
                    continue

                if text.startswith("/files"):
                    with self.lock:
                        seen = {f: i for f, i in self.shared_files.items() if self._may_see(sock, i["mid"])}
                        if not seen:
                            sock.sendall(b"No files currently shared in this room.\n")
                        else:
                            file_list_str = "[Shared Files in Room]\n"
                            for fid, info in seen.items():
                                _, ext = os.path.splitext(info['filename'])
                                ext_label = ext if ext else "no ext"
                                file_list_str += f"  ID {fid} ({ext_label}): '{info['filename']}' (Shared by {info['owner_name']}, {human_size(info['filesize'])})\n"
                            file_list_str += "[End Of Shared Files List]\n"
                            sock.sendall(file_list_str.encode("utf-8"))
                    continue

                if text.startswith("/download "):
                    parts = text.split(" ", 1)
                    if len(parts) == 2:
                        try:
                            fid = int(parts[1].strip())
                        except ValueError:
                            sock.sendall(b"Error: Invalid File ID.\n")
                            continue

                        owner_ip = None
                        file_port = None
                        filename = ""
                        owner_sock = None
                        owner_fp = ""
                        with self.lock:
                            if fid in self.shared_files and self._may_see(sock, self.shared_files[fid]["mid"]):
                                info = self.shared_files[fid]
                                owner_ip = info["owner_ip"]
                                file_port = info["file_port"]
                                filename = info["filename"]
                                owner_sock = info["owner_sock"]
                                owner_fp = info["fingerprint"]

                        if not owner_ip or not file_port:
                            sock.sendall(b"Error: File not found or owner is offline.\n")
                        else:
                            # One-time ticket: only a room member who asked through the server can
                            # download, so nobody else on the network can pull the file directly.
                            token = secrets.token_hex(16)
                            try:
                                owner_sock.sendall(f"FILE_TOKEN:{fid}:{token}\n".encode("utf-8"))
                            except OSError:
                                sock.sendall(b"Error: File not found or owner is offline.\n")
                                continue
                            sock.sendall(("FILE_HOST_INFO:" + json.dumps({
                                "fid": fid, "ip": owner_ip, "port": file_port, "fp": owner_fp,
                                "token": token, "name": filename}) + "\n").encode("utf-8"))
                    continue

                if text == "/status" or text.startswith("/status "):
                    arg = text[7:].strip()
                    if not arg:
                        with self.lock:
                            cur = self.clients[sock].get("status", "")
                        if cur:
                            sock.sendall(f"[Status] Your status is: {cur}\n".encode("utf-8"))
                        else:
                            sock.sendall(b"You have no status set. Usage: /status <text>  (or /status clear)\n")
                    elif arg.lower() in ("clear", "none", "off"):
                        with self.lock:
                            self.clients[sock]["status"] = ""
                        sock.sendall(b"SYS_ALERT:** Your status has been cleared **\n")
                    else:
                        arg = arg[:60]
                        with self.lock:
                            self.clients[sock]["status"] = arg
                        sock.sendall(f"SYS_ALERT:** Your status is now: {arg} **\n".encode("utf-8"))
                    continue

                if text == "/info" or text.startswith("/info "):
                    target = text[5:].strip().lstrip("@")
                    if not target:
                        sock.sendall(b"Usage: /info <username>\n")
                        continue
                    found = None
                    with self.lock:
                        for c in self.clients.values():
                            if c["username"].lower() == target.lower():
                                found = dict(c)
                                break
                    if not found:
                        sock.sendall(f"Error: User '{target}' is not online.\n".encode("utf-8"))
                    else:
                        role = "Host" if found["is_host"] else ("Operator" if found["is_op"] else "Member")
                        info_lines = [
                            f"[User Info] {found['username']}",
                            f"  Role: {role}",
                            f"  AFK: {'Yes' if found.get('is_afk') else 'No'}",
                            f"  Muted: {'Yes' if found['is_muted'] else 'No'}",
                            f"  Verified: {'Yes' if '@' in found['email'] else 'No'}",
                            f"  Status: {found.get('status') or '(none)'}",
                        ]
                        info_lines.append("[End Of User Info]")
                        sock.sendall(("\n".join(info_lines) + "\n").encode("utf-8"))
                    continue

                if text == "/export":
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /export.\n")
                        continue
                    with self.lock:
                        server_ip = get_lan_ip()
                        users = []
                        for c in self.clients.values():
                            ip = c["ip"]
                            if ip.startswith("127.") or ip == "::1":
                                ip = server_ip
                            users.append({
                                "username": c["username"],
                                "ip": ip,
                                "role": "Host" if c["is_host"] else ("Operator" if c["is_op"] else "Member"),
                                "afk": bool(c.get("is_afk")),
                                "muted": bool(c["is_muted"]),
                                "email": c["email"] if "@" in c["email"] else "",
                                "status": c.get("status", ""),
                            })
                        report = {
                            "room": self.room_name,
                            "server": f"{server_ip}:{self.port}",
                            "exported_by": username,
                            "locked": self.is_locked,
                            "join_muted": self.join_muted,
                            "verified_room": self.is_verified,
                            "domain": self.domain_restriction,
                            "shared_files": len(self.shared_files),
                            "banned": len(self.banned_records),
                            "users": users,
                        }
                    sock.sendall(("EXPORT_REPORT_DATA:" + json.dumps(report) + "\n").encode("utf-8"))
                    continue

                if text.startswith("/quit"):
                    break

                if text.startswith("/who"):
                    with self.lock:
                        names = ", ".join([f"{c['username']}{' (Host)' if c['is_host'] else (' (Op)' if c['is_op'] else '')}{' [Muted]' if c['is_muted'] else ''}{' (AFK)' if c.get('is_afk') else ''}" for c in self.clients.values()])
                    sock.sendall(f"Online: {names}\n".encode("utf-8"))
                    continue

                if text.startswith("/realname"):
                    with self.lock:
                        realnames = [f" - {c['username']}{' (AFK)' if c.get('is_afk') else ''}: {c['email']}" for c in self.clients.values()]
                    list_str = "\n".join(realnames)
                    sock.sendall(f"[Verified Email List]\n{list_str}\n[End Of Verified Email List]\n".encode("utf-8"))
                    continue

                if text.startswith("/ip"):
                    server_ip = get_lan_ip()
                    if self.encrypted:
                        enc_line = f"[Server Info] Encryption fingerprint: {format_fingerprint(self.fingerprint)}\n"
                    else:
                        enc_line = "[Server Info] Encryption: OFF (this room is unencrypted)\n"
                    sock.sendall(f"[Server Info] Server IP: {server_ip}:{self.port}\n{enc_line}".encode("utf-8"))
                    continue

                if text.startswith("/msg "):
                    parts = text.split(" ", 2)
                    if len(parts) < 3:
                        sock.sendall(b"Usage: /msg <username> <message>\n")
                        continue

                    target_query = parts[1].strip().lower()
                    dm_msg = parts[2].strip()
                    if not dm_msg:
                        sock.sendall(b"Usage: /msg <username> <message>\n")
                        continue

                    target_sock = None
                    target_name = ""
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["username"].lower().startswith(target_query):
                                target_sock = s
                                target_name = info["username"]
                                break

                    if target_sock:
                        timestamp = time.strftime("%H:%M:%S")
                        try:
                            target_sock.sendall(f"[{timestamp}] [PRIVATE from {username}] {dm_msg}\n".encode("utf-8"))
                            if target_sock != sock:
                                sock.sendall(f"[{timestamp}] [PRIVATE to {target_name}] {dm_msg}\n".encode("utf-8"))
                        except OSError:
                            sock.sendall(b"Error: Failed to deliver private message.\n")
                    else:
                        sock.sendall(f"User '{target_query}' not found.\n".encode("utf-8"))
                    continue

                if text.startswith("/server "):
                    dm_msg = text[8:].strip()
                    if not dm_msg:
                        sock.sendall(b"Usage: /server <message to host>\n")
                        continue

                    if not self.host_socket:
                        sock.sendall(b"Error: Host is not currently online in the room.\n")
                        continue

                    timestamp = time.strftime("%H:%M:%S")
                    try:
                        self.host_socket.sendall(f"[{timestamp}] [PRIVATE -> HOST from {username}] {dm_msg}\n".encode("utf-8"))
                        if sock != self.host_socket:
                            sock.sendall(f"[{timestamp}] [PRIVATE -> HOST to Host] {dm_msg}\n".encode("utf-8"))
                    except OSError:
                        sock.sendall(b"Error: Failed to deliver message to host.\n")
                    continue

                if text.startswith("/announce "):
                    announcement_text = text[10:].strip()
                    if not announcement_text:
                        sock.sendall(b"Usage: /announce <message>\n")
                        continue
                    timestamp = time.strftime("%H:%M:%S")
                    self._broadcast(f"[ANNOUNCEMENT] [{timestamp}] {username}: {announcement_text}\n")
                    continue

                if text.startswith("/muteall"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /muteall.\n")
                        continue
                    newly_muted = []
                    with self.lock:
                        for s, info in self.clients.items():
                            if not info["is_host"] and not info["is_op"] and not info["is_muted"]:
                                info["is_muted"] = True
                                newly_muted.append(s)
                    self._broadcast(f"SYS_ALERT:** All non-operator members have been muted by {username} **\n")
                    sock.sendall(f"Muted {len(newly_muted)} member(s).\n".encode("utf-8"))
                    continue

                if text.startswith("/unmuteall"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /unmuteall.\n")
                        continue
                    newly_unmuted = []
                    with self.lock:
                        for s, info in self.clients.items():
                            if info["is_muted"]:
                                info["is_muted"] = False
                                newly_unmuted.append(s)
                    self._broadcast(f"SYS_ALERT:** All members have been unmuted by {username} **\n")
                    sock.sendall(f"Unmuted {len(newly_unmuted)} member(s).\n".encode("utf-8"))
                    continue

                if text.startswith("/mutelist"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /mutelist.\n")
                        continue
                    with self.lock:
                        muted_names = [c["username"] for c in self.clients.values() if c["is_muted"]]
                    if not muted_names:
                        sock.sendall(b"No members are currently muted.\n")
                    else:
                        list_str = "\n".join(f"  - {name}" for name in muted_names)
                        sock.sendall(f"[Muted Members] ({len(muted_names)})\n{list_str}\n[End Of Muted Members]\n".encode("utf-8"))
                    continue

                if text.startswith("/mute "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /mute.\n")
                        continue
                    target_query = text[6:].strip().lower()
                    target_sock = None
                    target_name = ""
                    host_mute_attempt = False
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["username"].lower().startswith(target_query):
                                if info["is_host"]:
                                    host_mute_attempt = True
                                    break
                                target_sock = s
                                target_name = info["username"]
                                info["is_muted"] = True
                                break
                    if host_mute_attempt:
                        sock.sendall(b"Error: You cannot mute the server host.\n")
                        continue
                    if target_sock:
                        self._broadcast(f"SYS_ALERT:** {target_name} was muted by {username} **\n")
                        target_sock.sendall(b"SYS_ALERT:** You have been muted by an operator **\n")
                    else:
                        sock.sendall(f"User '{target_query}' not found.\n".encode("utf-8"))
                    continue

                if text.startswith("/unmute "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /unmute.\n")
                        continue
                    target_query = text[8:].strip().lower()
                    target_sock = None
                    target_name = ""
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["username"].lower().startswith(target_query):
                                target_sock = s
                                target_name = info["username"]
                                info["is_muted"] = False
                                break
                    if target_sock:
                        self._broadcast(f"SYS_ALERT:** {target_name} was unmuted by {username} **\n")
                        target_sock.sendall(b"SYS_ALERT:** You have been unmuted **\n")
                    else:
                        sock.sendall(f"User '{target_query}' not found.\n".encode("utf-8"))
                    continue

                if text.startswith("/op "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /op.\n")
                        continue
                    target_query = text[4:].strip().lower()
                    target_sock = None
                    target_name = ""
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["username"].lower().startswith(target_query):
                                target_sock = s
                                target_name = info["username"]
                                info["is_op"] = True
                                break
                    if target_sock:
                        self._broadcast(f"SYS_ALERT:** {target_name} was granted Operator status by {username} **\n")
                    else:
                        sock.sendall(f"User '{target_query}' not found.\n".encode("utf-8"))
                    continue

                if text.startswith("/unop "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /unop.\n")
                        continue
                    target_query = text[6:].strip().lower()
                    target_sock = None
                    target_name = ""
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["username"].lower().startswith(target_query):
                                if info["is_host"]:
                                    sock.sendall(b"Error: Cannot revoke operator privileges from the primary server host.\n")
                                    target_sock = None
                                    break
                                target_sock = s
                                target_name = info["username"]
                                info["is_op"] = False
                                break
                    if target_sock:
                        self._broadcast(f"SYS_ALERT:** {target_name} operator status was revoked by {username} **\n")
                    continue

                if text.startswith("/lock"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /lock.\n")
                        continue
                    self.is_locked = True
                    self._tell(sock, f"SYS_ALERT:** Room has been LOCKED by {username}. New connections will be rejected. **")
                    continue

                if text.startswith("/unlock"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /unlock.\n")
                        continue
                    self.is_locked = False
                    self._tell(sock, f"SYS_ALERT:** Room has been UNLOCKED by {username}. New connections are allowed. **")
                    continue

                if text.startswith("/password"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /password.\n")
                        continue
                    pw_str = self.password if self.password else "(No password set)"
                    sock.sendall(f"[Operator Info] Current Room Password: '{pw_str}'\n".encode("utf-8"))
                    continue

                if text.startswith("/config"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /config.\n")
                        continue
                    parts = text.split(" ", 2)
                    if len(parts) < 3:
                        sock.sendall(
                            b"[Config Usage]\n"
                            b"  /config name <new_name>\n"
                            b"  /config password <new_pw | none>\n"
                            b"  /config domain <domain | none>\n"
                            b"  /config verify <on | off>\n"
                            b"  /config join_muted <on | off>\n"
                            b"  /config encryption <on | off>  (affects new joiners only)\n"
                            b"  /config motd <welcome text | none>\n"
                            b"  /config history <0-200>  (earlier messages shown to new joiners)\n"
                            b"  /config max_users <number | 0 for no limit>\n"
                            b"[End Of Config Usage]\n"
                        )
                        continue
                    key, val = parts[1].lower(), parts[2].strip()
                    if key == "name":
                        self.room_name = val
                        self._tell(sock, f"SYS_ALERT:** {username} changed room name to '{val}' **")
                    elif key == "password":
                        self.password = "" if val.lower() == "none" else val
                        sock.sendall(f"[Operator Info] Password updated to: '{self.password}'\n".encode("utf-8"))
                    elif key == "domain":
                        self.domain_restriction = "" if val.lower() == "none" else val.lower()
                        sock.sendall(f"[Operator Info] Domain restriction updated to: '{self.domain_restriction}'\n".encode("utf-8"))
                    elif key == "verify":
                        if val.lower() in ("on", "true", "1"):
                            self.is_verified = True
                            self._tell(sock, "SYS_ALERT:** Room security mode changed: 2FA Verification Enabled **")
                        elif val.lower() in ("off", "false", "0"):
                            self.is_verified = False
                            self._tell(sock, "SYS_ALERT:** Room security mode changed: 2FA Verification Disabled **")
                        else:
                            sock.sendall(b"Error: Use '/config verify on' or '/config verify off'\n")
                    elif key == "join_muted":
                        if val.lower() in ("on", "true", "1"):
                            self.join_muted = True
                            self._tell(sock, "SYS_ALERT:** Room setting changed: New joiners will be automatically muted **")
                        elif val.lower() in ("off", "false", "0"):
                            self.join_muted = False
                            self._tell(sock, "SYS_ALERT:** Room setting changed: New joiners will NOT be automatically muted **")
                        else:
                            sock.sendall(b"Error: Use '/config join_muted on' or '/config join_muted off'\n")
                    elif key in ("encryption", "encrypted"):
                        if val.lower() in ("on", "true", "1"):
                            if not HAS_CRYPTO or self.identity is None:
                                sock.sendall(b"Error: The host needs the encryption add-on first. The host can type /addons to install it.\n")
                            elif self.encrypted:
                                sock.sendall(b"[Operator Info] Encryption is already ON.\n")
                            else:
                                self.encrypted = True
                                self._tell(sock, "SYS_ALERT:** Room setting changed: Encryption ENABLED. New joiners need the encryption add-on; people already connected stay on their current (unencrypted) connection until they rejoin. **")
                        elif val.lower() in ("off", "false", "0"):
                            if not self.encrypted:
                                sock.sendall(b"[Operator Info] Encryption is already OFF.\n")
                            else:
                                self.encrypted = False
                                self._tell(sock, "SYS_ALERT:** Room setting changed: Encryption DISABLED. New joiners will connect WITHOUT encryption; people already connected stay encrypted until they rejoin. **")
                        else:
                            sock.sendall(b"Error: Use '/config encryption on' or '/config encryption off'\n")
                    elif key == "motd":
                        self.motd = "" if val.lower() == "none" else val[:300]
                        self._tell(sock, f"[Operator Info] Welcome text is now: {self.motd or '(none)'}")
                    elif key == "history" and val.isdecimal() and int(val) <= 200:
                        self.history_size = int(val)
                        self._tell(sock, f"SYS_ALERT:** Room setting changed: new joiners see the last {val} message(s) **")
                    elif key == "max_users" and val.isdecimal():
                        self.max_users = int(val)
                        self._tell(sock, f"[Operator Info] Maximum users: {val if self.max_users else 'no limit'}")
                    else:
                        sock.sendall(b"Error: Unknown config key or value. Type /config to see the options.\n")
                    continue

                if text.startswith("/advance") or text.startswith("/advanced"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /advance.\n")
                        continue
                    with self.lock:
                        op_count = sum(1 for c in self.clients.values() if c["is_op"])
                        muted_count = sum(1 for c in self.clients.values() if c["is_muted"])
                        stats_lines = [
                            "[Advanced Server Statistics]",
                            f"  Room Name       : {self.room_name}",
                            f"  Script Version  : {VERSION}",
                            f"  LAN Address     : {get_lan_ip()}:{self.port}",
                            f"  Room Lock Status: {'LOCKED' if self.is_locked else 'UNLOCKED'}",
                            f"  Join Muted      : {'ENABLED' if self.join_muted else 'DISABLED'}",
                            f"  Online Clients  : {len(self.clients)} ({op_count} Operators)",
                            f"  Muted Clients   : {muted_count}",
                            f"  Shared Files    : {len(self.shared_files)}",
                            f"  Slow Mode       : {str(self.slowmode) + ' s' if self.slowmode else 'OFF'}",
                            f"  Max Users       : {self.max_users or 'No limit'}",
                            f"  History Shown   : {self.history_size} message(s)",
                            f"  Filtered Words  : {len(self.word_filter)}",
                            f"  Encryption      : {'ON' if self.encrypted else 'OFF'}",
                            f"  Verified (2FA)  : {self.is_verified}",
                            f"  Domain Restr.   : {self.domain_restriction if self.domain_restriction else 'None'}",
                            f"  Banned Summary  : {len(self.banned_records)} entrie(s)",
                            "[End Of Advanced Server Statistics]",
                        ]
                        stats = "".join(f"STATS:{ln}\n" for ln in stats_lines)
                    sock.sendall(stats.encode("utf-8"))
                    continue

                if text.startswith("/kick "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /kick.\n")
                        continue
                    target_query = text[6:].strip().lower()
                    if not target_query:
                        sock.sendall(b"Usage: /kick <username>\n")
                        continue

                    target_sock = None
                    target_name = ""
                    host_kick_attempt = False
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["username"].lower().startswith(target_query):
                                if info["is_host"]:
                                    host_kick_attempt = True
                                    break
                                target_sock = s
                                target_name = info["username"]
                                break

                    if host_kick_attempt:
                        sock.sendall(b"Error: You cannot kick the server host.\n")
                        continue

                    if target_sock and target_sock != sock:
                        try:
                            target_sock.expelled = True
                            target_sock.sendall(b"KICKED:You have been kicked from the room by an operator.\n")
                            target_sock.close()
                        except OSError:
                            pass
                        self._broadcast(f"SYS_ALERT:** {target_name} was kicked by {username} **\n")
                        sock.sendall(f"Successfully kicked {target_name}.\n".encode("utf-8"))
                    else:
                        sock.sendall(f"User '{target_query}' not found or cannot kick yourself.\n".encode("utf-8"))
                    continue

                if text.startswith("/ban "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /ban.\n")
                        continue
                    target_query = text[5:].strip().lower()
                    if not target_query:
                        sock.sendall(b"Usage: /ban <username or email>\n")
                        continue

                    target_sock = None
                    target_name = ""
                    host_ban_attempt = False
                    with self.lock:
                        for s, info in self._exact_first(target_query):
                            if info["username"].lower() == target_query or info["email"].lower() == target_query or info["username"].lower().startswith(target_query):
                                if info["is_host"]:
                                    host_ban_attempt = True
                                    break
                                target_sock = s
                                target_name = info["username"]
                                self.banned_records.append({
                                    "username": info["username"].lower(),
                                    "ip": info["ip"],
                                    "email": info["email"].lower() if info["email"] else ""
                                })
                                break

                    if host_ban_attempt:
                        sock.sendall(b"Error: You cannot ban the server host.\n")
                        continue

                    if target_sock and target_sock != sock:
                        try:
                            target_sock.expelled = True
                            target_sock.sendall(b"BANNED:You have been banned from the room by an operator.\n")
                            target_sock.close()
                        except OSError:
                            pass
                        self._broadcast(f"SYS_ALERT:** {target_name} was banned by {username} **\n")
                        sock.sendall(f"Successfully banned {target_name}.\n".encode("utf-8"))
                    else:
                        sock.sendall(f"User or email '{target_query}' not found or cannot ban yourself.\n".encode("utf-8"))
                    continue

                if text.startswith("/banlist"):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /banlist.\n")
                        continue
                    with self.lock:
                        if not self.banned_records:
                            sock.sendall(b"No users are currently banned from this room.\n")
                        else:
                            ban_str = f"[Banned Records List] ({len(self.banned_records)})\n"
                            for idx, rec in enumerate(self.banned_records, 1):
                                u = rec["username"] if rec["username"] else "N/A"
                                e = rec["email"] if rec["email"] else "N/A"
                                ban_str += f"  {idx}. User: '{u}' | IP: '{rec['ip']}' | Email: '{e}'\n"
                            ban_str += "[End Of Banned Records List]\n"
                            sock.sendall(ban_str.encode("utf-8"))
                    continue

                if text.startswith("/unban "):
                    if not self._is_admin(sock):
                        sock.sendall(b"Error: Operator privileges required for /unban.\n")
                        continue
                    target_query = text[7:].strip().lower()
                    if not target_query:
                        sock.sendall(b"Usage: /unban <username, email, or IP>\n")
                        continue

                    matched_record = None
                    with self.lock:
                        for rec in self.banned_records:
                            if rec["username"] == target_query or rec["username"].startswith(target_query):
                                matched_record = rec
                                break
                        if matched_record is None:
                            for rec in self.banned_records:
                                if rec["email"] and (rec["email"] == target_query or rec["email"].startswith(target_query)):
                                    matched_record = rec
                                    break
                        if matched_record is None:
                            for rec in self.banned_records:
                                if rec["ip"] == target_query:
                                    matched_record = rec
                                    break
                        if matched_record:
                            self.banned_records.remove(matched_record)

                    if matched_record:
                        label = matched_record["username"] if matched_record["username"] else target_query
                        self._broadcast(f"SYS_ALERT:** {label} was unbanned by {username} **\n")
                    else:
                        sock.sendall(f"'{target_query}' was not found in the ban list.\n".encode("utf-8"))
                    continue

                if text.startswith("/"):
                    # Never post a mistyped command: it could contain a password.
                    word = text.split()[0].lower()
                    if word in ALL_COMMANDS:
                        self._tell(sock, f"Error: {word} needs more information. Type /help to see how to use it.")
                    else:
                        close = difflib.get_close_matches(word, ALL_COMMANDS, 1)
                        hint = f"Did you mean {close[0]}?" if close else "Type /help to see every command."
                        self._tell(sock, f"Error: There is no command {word}. {hint}")
                    continue

                self._handle_say(sock, json.dumps({"text": text}))

        except (OSError, ValueError, KeyError):
            pass      # the connection dropped, or its owner was removed from the room
        finally:
            with self.lock:
                if sock in self.clients:
                    username = self.clients[sock]["username"]
                self._cleanup_disconnected_client_locked(sock)
            sock.close()
            if is_host_client:
                # The host left: tell everyone and close the room (no separate "left the room" line).
                self.stop()
            elif was_member and not sock.superseded:
                self._broadcast(f"SYS_LEAVE:** {username} left the room **\n")


class TextPeer(tk.Text):
    """A second view on a text box: the same text, colours and pictures, but its own cursor and scrolling."""

    def __init__(self, first, master, **options):
        tk.BaseWidget._setup(self, master, {})
        self.tk.call((first._w, "peer", "create", self._w) + self._options(options))


class ChatApp:
    def __init__(self, root):
        self.root = root
        self.settings = Settings()
        self.root.title(f"LAN-Link {VERSION}")
        self.root.minsize(560, 560)
        geo = self.settings["geometry"]
        m = re.fullmatch(r"(\d+)x(\d+)", geo)
        if m and int(m.group(1)) <= root.winfo_screenwidth() and int(m.group(2)) <= root.winfo_screenheight():
            self.root.geometry(geo)
        else:
            self.root.geometry("900x700")

        self.ui_mode = self.settings["ui_mode"]
        self.style = ttk.Style(self.root)
        try:
            self.style.theme_use("clam")    # the one built-in style whose colours can be changed on every OS
        except tk.TclError:
            pass
        self.sock = None
        self.connected = False
        self.is_host = False
        self.my_username = ""
        self.my_uid = None
        self.room_server = None
        self.event_queue = queue.Queue()

        self.user_email = ""
        self.is_user_verified = False

        # What is on the chat screen: {"line": text} or {"msg": message id}, in order
        self.entries = collections.OrderedDict()
        self.next_entry = 1
        self.messages = {}             # message id -> message
        self.msg_entry_no = {}         # message id -> entry number
        self.thumbs = {}               # message id -> PhotoImage
        self.users = []
        self.typing = {}               # username -> time they last typed
        self.last_typing_sent = 0
        self.pinned = None
        self.compose_mode = None       # ("reply" | "edit", message id)
        self.sent_history = []
        self.sent_pos = 0
        self.complete_state = None
        self.unread = 0
        self.hidden_by_eject = False   # after a panic eject nothing may pop up on screen
        self.toast = None
        self.dms = {}                  # name in lower case -> [(mine, time, text)]
        self.dm_windows = {}
        self.ignored = set()           # uids
        self.warns = {}                # uid as text -> how many warnings. Stays empty for people who aren't operators
        self.warnings_waiting = []
        self.todos = []
        self.todo_win = self.maker_win = None
        self.timer = None
        self.sketch = None
        self.tables = {}               # chess and blackjack windows
        self.camera_win = self.photo_win = None
        self.photo_data = {}           # message id -> JPEG that was fetched
        self.photo_errors = {}
        self.photo_queue = []
        self.photo_busy = None
        self.recorder = None
        self.mic_win = None
        self.lives = {}                # id -> every live and call I could join
        self.live = None               # the one I am in
        self.live_not = None           # the one I am leaving for another
        self.live_video = self.live_cam = None
        self.live_cam_tries = 0
        self.hub = MediaHub()          # passes sound and video on for lives and calls that run through this computer
        self.media = self.media_way = None      # my own end of it, and through which computer
        self.ring_win = self.ring_file = None
        self.live_in = self.live_talk = self.live_show = False      # I joined it; I just pressed the button for my microphone or camera
        self.live_mic = self.live_out = self.live_win = self.live_run = None
        self.live_mic_since = self.live_tested = 0
        self.live_out_error = ""
        self.talk_down, self.talk_timer = False, None         # the push to talk key
        self.talk_code, self.talk_watch = 0, None             # the number of the key that is held, and the check that it still is
        self.picking, self.pick_folder = False, ""            # a file window is open, and the folder that was used last
        self.last_mic = None                                  # (name, microphone) that was on before
        self.live_heard = {}           # uid -> when we last heard them
        self.live_mics = {}            # uid -> when their microphone last sent something
        self.voice_files = {}          # message id -> .wav that was fetched
        self.voice_wanted = None
        self.voice_playing = (None, 0)
        self.song_files, self.song_playing, self.song_wanted, self.song_loading = {}, None, None, set()       # MP3s, by file number
        self.song_asked = (None, 0)
        self.ejected_at = 0

        self.chat_paused = False
        self.paused_buffer = []
        self.eject_level = self.settings["eject_level"]
        self.eject_key = self.settings["eject_key"]
        self.last_key_time = 0
        self._tk_key_down = False        # ignores OS auto-repeat while a key is held (in-app)
        self._global_key_down = False    # same, for the system-wide listener
        self._last_eject_time = 0        # stops one double-tap from ejecting twice
        self.global_listener = None
        self._bound_eject_keys = ()

        # In-app binding (works whenever the LAN-Link window has focus, on every OS)
        self._bind_eject_key(self.eject_key)
        self.root.bind_all("<KeyPress>", lambda e: self._talk_key_event(e, True))
        self.root.bind_all("<KeyRelease>", lambda e: self._talk_key_event(e, False))
        self.root.bind_all("<FocusOut>", lambda e: self.talk_down and self.root.after(50, self._talk_focus_lost))

        # System-wide listener for when the window is NOT focused (requires pynput)
        self._start_global_listener()

        self.my_shared_files = {}      # file id -> path
        self.pending_shares = {}       # nonce -> path
        self.temp_files = []           # zips made by /sharefolder, deleted on exit
        self.transfers = []
        self.transfers_win = None
        self.files = []                # what can be downloaded, for the Files window
        self.settings_win = None
        self.addons_win = None
        self.control_win = None
        self.console_win = None
        self.groups_win = None
        self.groups = {}               # group chats I am in: gid -> name and members
        self.group_logs = {}
        self.pending_gc, self.file_gc = {}, {}      # which group chat a file was shared in, so it never ends up in the room
        self.group_msgs = {}           # id -> message in a group chat
        self.voice_gc = None           # the group chat a recording is for
        self.group_unread = {}
        self.group_open = self.group_wanted = None
        self.addon_state = {}          # name -> what is happening, or what went wrong
        self.addon_queue = []
        self.addon_busy = False
        self.board = None
        self.board_canvas = None
        self.board_items = {w: {"strokes": [], "texts": {}} for w in ("all", "me")}      # everyone's board and my own
        self.board_mode = "all"
        self.board_edit = None
        self.send_lock = threading.Lock()
        self.games = {}                # game id -> window parts

        # Reconnecting after a dropped connection
        self.session_no = 0            # goes up when we leave, so late threads know they are stale
        self.last_join = None
        self.resume_token = ""
        self.reconnect_tries = 0
        self.last_rx = time.time()
        self.ping_sent = None

        if HAS_CRYPTO:
            self.identity = load_or_create_identity()
            self.identity_fp = fingerprint_of(_public_raw(self.identity.public_key()))
        else:
            self.identity = None
            self.identity_fp = NO_FINGERPRINT
        self.connection_encrypted = False   # whether OUR current room connection is encrypted
        self.file_tokens = {}          # one-time download tickets: token -> (file id, expiry time)
        self.file_tokens_lock = threading.Lock()

        self.file_server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.file_server_socket.bind(("0.0.0.0", 0))
        self.file_server_port = self.file_server_socket.getsockname()[1]
        self.file_server_socket.listen()
        threading.Thread(target=self._file_server_accept_loop, daemon=True).start()

        self.all_discovered_rooms = []
        self.filtered_rooms = []
        self.displayed_rooms = []
        self.rooms_loaded_count = 0
        self.selected_room = None

        footer_frame = ttk.Frame(self.root, padding=(10, 2))
        footer_frame.pack(side="bottom", fill="x")

        self.version_lbl = ttk.Label(footer_frame, text=f"LAN-Link {VERSION}", font=("", 9, "bold"), style="Muted.TLabel")
        self.version_lbl.pack(side="left")
        ttk.Button(footer_frame, text="⚙ Settings", style="Small.TButton", command=self.open_settings).pack(side="right")
        self.system_btn = ttk.Button(footer_frame, style="Small.TButton", command=self.toggle_system_chat)
        self.system_btn.pack(side="right", padx=6)

        self._build_home_frame()
        self._build_host_frame()
        self._build_search_frame()
        self._build_join_frame()
        self._build_chat_frame()
        self._apply_ui_theme()
        self._show_home()

        self.root.bind("<FocusIn>", self._on_focus)
        self.root.bind("<Control-f>", lambda e: self.open_search())
        self.root.after(100, self._drain_queue)
        self.root.after(1000, self._every_second)
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ------------------------------------------------------------------
    #  Panic key
    # ------------------------------------------------------------------
    def _bind_eject_key(self, name):
        for ks in self._bound_eject_keys:
            for event in ("KeyPress", "KeyRelease"):
                try:
                    self.root.unbind_all(f"<{event}-{ks}>")
                except tk.TclError:
                    pass
        self._bound_eject_keys = EJECT_KEYS[name][0]
        self._tk_key_down = False
        # Key names that don't exist on this system are skipped safely.
        for ks in self._bound_eject_keys:
            for event, handler in (("KeyPress", self._check_keypress),
                                   ("KeyRelease", self._on_eject_key_release)):
                try:
                    self.root.bind_all(f"<{event}-{ks}>", handler)
                except tk.TclError:
                    pass

    def _start_global_listener(self):
        if not HAS_PYNPUT:
            print("LAN-Link: 'pynput' is not installed, so the eject key only works while "
                  "the window is focused. Add-ons on the first screen can install it.", file=sys.stderr)
            return
        try:
            self.global_listener = pynput_keyboard.Listener(
                on_press=self._on_global_keypress,
                on_release=self._on_global_keyrelease,
            )
            self.global_listener.daemon = True
            self.global_listener.start()
        except Exception as e:
            self.global_listener = None
            print(f"LAN-Link: system-wide eject key unavailable ({e}). "
                  "It will only work while the window is focused.", file=sys.stderr)

    def _file_server_accept_loop(self):
        while True:
            try:
                sock, addr = self.file_server_socket.accept()
                threading.Thread(target=self._handle_direct_upload, args=(sock, addr), daemon=True).start()
            except OSError:
                break

    def share_files(self, gc=None):
        if not self.connected:
            return
        paths = self._pick("askopenfilenames", title="Select files to share", parent=self.root)
        for path in paths:
            self._register_share(path, gc)

    def share_folder(self, gc=None):
        if not self.connected:
            return
        folder = self._pick("askdirectory", title="Select a folder to share as a .zip", parent=self.root)
        if not folder:
            return
        self._note(f"Zipping '{os.path.basename(folder) or folder}' ...")
        threading.Thread(target=self._zip_folder_bg, args=(folder, self.session_no, gc), daemon=True).start()

    def _zip_folder_bg(self, folder, session, gc=None):
        base = safe_filename(os.path.basename(os.path.normpath(folder)) or "folder")
        tmpdir = tempfile.mkdtemp(prefix="lan-link-")
        self.temp_files.append(tmpdir)
        path = os.path.join(tmpdir, base + ".zip")
        try:
            with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
                for where, _, names in os.walk(folder):
                    for n in names:
                        full = os.path.join(where, n)
                        if os.path.isfile(full) and not os.path.islink(full):
                            z.write(full, os.path.join(base, os.path.relpath(full, folder)))
            self.event_queue.put(("share_ready", (path, session, gc)))
        except (OSError, ValueError, zipfile.BadZipFile) as e:
            self.event_queue.put(("chat", f"SYS_ALERT:** Could not zip the folder: {e} **"))

    def _register_share(self, path, gc=None):
        try:
            size = os.path.getsize(path)
        except OSError as e:
            self._note(f"Error sharing file: {e}")
            return
        nonce = secrets.token_hex(8)
        self.pending_shares[nonce] = path
        self.pending_gc[nonce] = gc
        self._send("__SHARE__:" + json.dumps({
            "nonce": nonce, "gc": gc, "fp": self.identity_fp if self.connection_encrypted else NO_FINGERPRINT,
            "size": size, "port": self.file_server_port, "name": os.path.basename(path),
            "thumb": self._make_thumbnail(path, size)}))

    def _make_thumbnail(self, path, size):
        """A small PNG preview for pictures ('' if it can't be made). JPG needs the optional Pillow module."""
        ext = os.path.splitext(path)[1].lower()
        if size > 15 * 1024 * 1024 or ext not in (".png", ".gif", ".jpg", ".jpeg", ".bmp", ".webp"):
            return ""
        data = b""
        try:
            from PIL import Image
            with Image.open(path) as im:
                im.thumbnail((200, 150))
                out = io.BytesIO()
                im.convert("RGBA").save(out, "PNG")
                data = out.getvalue()
        except Exception:
            if ext not in (".png", ".gif"):
                return ""
            tmp = None
            try:
                img = tk.PhotoImage(master=self.root, file=path)
                k = max(1, -(-img.width() // 200), -(-img.height() // 150))
                small = img.subsample(k, k)
                fd, tmp = tempfile.mkstemp(suffix=".png")
                os.close(fd)
                small.write(tmp, format="png")
                with open(tmp, "rb") as f:
                    data = f.read()
            except (tk.TclError, OSError):
                return ""
            finally:
                if tmp:
                    try:
                        os.remove(tmp)
                    except OSError:
                        pass
        b64 = base64.b64encode(data).decode("ascii")
        return b64 if valid_thumbnail(b64) else ""

    # ------------------------------------------------------------------
    #  Downloads
    # ------------------------------------------------------------------
    def _new_transfer(self, direction, name, size, peer, **extra):
        t = {"dir": direction, "name": name, "size": size, "done": 0, "peer": peer, "state": "active",
             "error": "", "cancel": False, "started": time.time(), "start_at": 0, "path": "", "fid": None}
        t.update(extra)
        self.transfers.append(t)
        return t

    def _take_file_token(self, fid, token, wait=3.0):
        """Spend a one-time download ticket. Waits briefly in case the server's
        notice to us is a moment behind the downloader's connection."""
        deadline = time.time() + wait
        while True:
            now = time.time()
            with self.file_tokens_lock:
                for t in [t for t, (_, exp) in self.file_tokens.items() if exp < now]:
                    del self.file_tokens[t]
                entry = self.file_tokens.get(token)
                if entry and entry[0] == fid:
                    del self.file_tokens[token]
                    return True
            if now >= deadline:
                return False
            time.sleep(0.1)

    # ------------------------------------------------------------------
    #  Sending files to other people
    # ------------------------------------------------------------------
    def _handle_direct_upload(self, raw_sock, addr):
        sock = raw_sock
        t = None
        try:
            raw_sock.settimeout(10.0)
            if self.connection_encrypted:
                sock = secure_server_handshake(raw_sock, self.identity)
            req = sock.recv(1024).decode("utf-8").strip()
            media = re.fullmatch(r"MEDIA:([av]):([0-9a-f]{32})", req)
            if media:                  # somebody in a live or call that runs through this computer
                sock.settimeout(None)
                self.hub.serve(sock, *media.groups())
                return
            sock.settimeout(120)
            parts = req.split(":")
            if len(parts) != 4 or parts[0] != "GET_FILE":
                return
            fid, token, offset = int(parts[1]), parts[2], int(parts[3])
            filepath = self.my_shared_files.get(fid)
            if not self._take_file_token(fid, token):
                sock.sendall(b"ERR:Not authorised\n")
                return
            if not filepath or not os.path.isfile(filepath):
                sock.sendall(b"ERR:File no longer available\n")
                return
            size = os.path.getsize(filepath)
            offset = offset if 0 <= offset <= size else 0
            t = self._new_transfer("up", os.path.basename(filepath), size, f"to {addr[0]}")
            sha = hashlib.sha256()
            with open(filepath, "rb") as f:
                sock.sendall(f"OK:{size}:{offset}\n".encode("utf-8"))
                pos = 0
                while pos < size:
                    # The receiver already has everything before 'offset', but it still counts for the checksum.
                    limit = offset - pos if pos < offset else size - pos
                    chunk = f.read(min(65536, limit))
                    if not chunk:
                        raise OSError("the file changed while it was being sent")
                    sha.update(chunk)
                    if pos >= offset:
                        sock.sendall(chunk)
                        TRAFFIC.pace(True, len(chunk))
                    pos += len(chunk)
                    t["done"] = pos
                    if t["cancel"]:
                        raise OSError("cancelled")
            sock.sendall(sha.hexdigest().encode("ascii"))
            t["state"] = "done"
        except Exception as e:
            if t:
                t["state"], t["error"] = "failed", str(e)
            print(f"[P2P Server] Error uploading file: {e}", file=sys.stderr)
        finally:
            try:
                sock.close()
            except OSError:
                pass

    # ------------------------------------------------------------------
    #  Screens
    # ------------------------------------------------------------------
    def _build_home_frame(self):
        self.home_frame = ttk.Frame(self.root, padding=25)

        title_frame = ttk.Frame(self.home_frame)
        title_frame.pack(pady=(10, 2))
        self.title_labels = [tk.Label(title_frame, text=t, font=("", 26, "bold")) for t in ("LAN", "-", "Link")]
        for lbl in self.title_labels:
            lbl.pack(side="left")

        ttk.Label(self.home_frame, text="made by Daniel Cave", font=("", 9, "italic"), style="Muted.TLabel").pack(pady=(0, 2))
        ttk.Label(self.home_frame, text="Code licensed under the Daniel Cave Personal-Use License (DPUL-1.0)", font=("", 8), style="Muted.TLabel").pack(pady=(0, 8))

        github_lbl = ttk.Label(self.home_frame, text="LAN-Link GitHub", font=("", 9, "underline"), style="Link.TLabel", cursor="hand2")
        github_lbl.pack(pady=(0, 15))
        github_lbl.bind("<Button-1>", lambda e: webbrowser.open("https://github.com/DD-Dan11233456/LAN-Link/tree/main"))

        self.account_card = ttk.LabelFrame(self.home_frame, text=" Account Status ", padding=12)
        self.account_card.pack(fill="x", pady=(0, 20))

        self.account_status_var = tk.StringVar(value="Current Status: Guest (Unverified)")
        ttk.Label(self.account_card, textvariable=self.account_status_var, font=("", 10, "bold")).pack(anchor="w")

        btn_box = ttk.Frame(self.account_card)
        btn_box.pack(fill="x", pady=(8, 0))

        self.verify_email_btn = ttk.Button(btn_box, text="Verify Email via 2FA", command=self._prompt_verify_email)
        self.verify_email_btn.pack(side="left")

        self.guest_toggle_btn = ttk.Button(btn_box, text="Switch to Guest Mode", command=self._switch_to_guest)
        self.guest_toggle_btn.pack(side="left", padx=(6, 0))

        ttk.Label(self.home_frame, text="Chat & direct P2P share files with anyone on your local network.", style="Muted.TLabel").pack(pady=(0, 15))
        ttk.Button(self.home_frame, text="Host a Room", style="Accent.TButton", command=self._show_host).pack(fill="x", ipady=8, pady=6)
        ttk.Button(self.home_frame, text="Join a Room", style="Accent.TButton", command=self._enter_search).pack(fill="x", ipady=8, pady=6)

        ttk.Button(self.home_frame, text="Add-ons", command=self.open_addons).pack(fill="x", ipady=4, pady=6)

        theme_row = ttk.Frame(self.home_frame)
        theme_row.pack(pady=(18, 0))
        ttk.Label(theme_row, text="Theme:", style="Muted.TLabel").pack(side="left", padx=(0, 6))
        for n, t in THEMES.items():
            if n not in SECRET_THEMES and n != 9:
                ttk.Button(theme_row, text=t["name"], style="Small.TButton",
                           command=lambda n=n: self.set_theme(n)).pack(side="left", padx=2)
        ttk.Button(theme_row, text="My theme", style="Small.TButton", command=self.use_custom_theme).pack(side="left", padx=2)

    def _prompt_verify_email(self):
        use_txt = messagebox.askyesno("Verification Method", "Load credentials from a .txt file to skip manual entry?\n\nFormat (3 lines):\n1. Receiver Email\n2. Sender Email\n3. Sender Password")
        if use_txt:
            filepath = self._pick("askopenfilename", title="Select Config TXT", filetypes=[("Text Files", "*.txt")], parent=self.root)
            if not filepath:
                return
            try:
                with open(filepath, "r") as f:
                    lines = [l.strip() for l in f.readlines() if l.strip()]
                if len(lines) >= 3:
                    recipient_email = lines[0].lower()
                    smtp_sender = lines[1]
                    smtp_password = lines[2]
                else:
                    messagebox.showerror("Error", "TXT file must contain at least 3 lines.")
                    return
            except Exception as e:
                messagebox.showerror("Error", f"Could not read file: {e}")
                return
        else:
            recipient_email = simpledialog.askstring("Account Verification", "Enter your email address to verify:", parent=self.root)
            if not recipient_email or "@" not in recipient_email:
                if recipient_email is not None:
                    messagebox.showerror("Error", "Please enter a valid email address.")
                return

            smtp_sender = simpledialog.askstring("SMTP Sender Email", "Enter sender Gmail address (to send OTP):", parent=self.root)
            if not smtp_sender:
                return

            smtp_password = simpledialog.askstring("SMTP App Password", "Enter 16-character Gmail App Password:", show="*", parent=self.root)
            if not smtp_password:
                return

            recipient_email = recipient_email.strip().lower()

        generated_code = f"{secrets.randbelow(1_000_000):06d}"

        try:
            send_verification_email(smtp_sender, smtp_password, recipient_email, generated_code)
            messagebox.showinfo("Email Sent", f"A 6-digit verification code was sent to {recipient_email}.\nPlease check your inbox/spam folder.")
        except Exception as e:
            messagebox.showerror("Failed to Send Email", f"SMTP Error: {e}\n\nMake sure 2FA is on and you are using a 16-character Gmail App Password.")
            return

        user_entered_code = simpledialog.askstring("Enter 2FA Code", f"Enter the 6-digit verification code sent to {recipient_email}:", parent=self.root)

        if user_entered_code and user_entered_code.strip() == generated_code:
            self.user_email = recipient_email
            self.is_user_verified = True
            self.account_status_var.set(f"Current Status: Verified ({self.user_email})")
            messagebox.showinfo("Success", f"Verification Successful! You are now logged in as {self.user_email}.")
        else:
            messagebox.showerror("Verification Failed", "Incorrect 2FA code entered. Verification aborted.")

    def _switch_to_guest(self):
        self.user_email = ""
        self.is_user_verified = False
        self.account_status_var.set("Current Status: Guest (Unverified)")
        messagebox.showinfo("Guest Mode", "Switched to Guest Mode.")

    def _build_host_frame(self):
        self.host_frame = ttk.Frame(self.root, padding=20)
        ttk.Label(self.host_frame, text="Host a Room", font=("", 12, "bold")).pack(anchor="w", pady=(0, 12))

        fields = ttk.Frame(self.host_frame)
        fields.pack(fill="x")

        ttk.Label(fields, text="Room name:").grid(row=0, column=0, sticky="w", pady=3)
        self.host_room_entry = ttk.Entry(fields)
        self.host_room_entry.insert(0, self.settings["room_name"])
        self.host_room_entry.grid(row=0, column=1, sticky="ew", pady=3)

        ttk.Label(fields, text="Password (optional):").grid(row=1, column=0, sticky="w", pady=3)
        self.host_pw_entry = ttk.Entry(fields, show="*")
        self.host_pw_entry.grid(row=1, column=1, sticky="ew", pady=3)

        ttk.Label(fields, text="Your username:").grid(row=2, column=0, sticky="w", pady=3)
        self.host_username_entry = ttk.Entry(fields)
        self.host_username_entry.insert(0, self.settings["username"])
        self.host_username_entry.grid(row=2, column=1, sticky="ew", pady=3)

        self.encrypt_var = tk.BooleanVar(value=False)
        self.encrypt_chk = ttk.Checkbutton(fields, variable=self.encrypt_var)
        self.encrypt_chk.grid(row=3, column=0, columnspan=2, sticky="w", pady=(6, 0))
        self.encrypt_btn = ttk.Button(fields, text="Install", style="Small.TButton", command=lambda: self.open_addons("crypto"))
        self.encrypt_btn.grid(row=3, column=1, sticky="e", pady=(6, 0))
        self._show_encrypt_option()

        chk_frame = ttk.Frame(fields)
        chk_frame.grid(row=4, column=0, columnspan=2, sticky="w", pady=6)

        self.is_verified_var = tk.BooleanVar(value=False)
        self.verified_chk = ttk.Checkbutton(chk_frame, text="Verified Server (Requires 2FA for Joiners)", variable=self.is_verified_var, command=self._toggle_host_verified_options)
        self.verified_chk.pack(side="left")

        self.load_host_config_btn = ttk.Button(chk_frame, text="Load Config (.txt)", command=self._load_host_config_txt)
        self.load_host_config_btn.pack(side="left", padx=(10, 0))

        self.remember_var = tk.BooleanVar(value=self.settings["remember_room"])
        ttk.Checkbutton(fields, text="Remember this room's rules, bans and to-do list for next time (not the password or chat)",
                        variable=self.remember_var).grid(row=8, column=0, columnspan=2, sticky="w", pady=(6, 0))

        self.domain_label = ttk.Label(fields, text="Allowed Domain/Email (Optional):")
        self.domain_label.grid(row=5, column=0, sticky="w", pady=3)
        self.domain_entry = ttk.Entry(fields)
        self.domain_entry.grid(row=5, column=1, sticky="ew", pady=3)

        self.smtp_email_label = ttk.Label(fields, text="Sender Email (Host Gmail):")
        self.smtp_email_label.grid(row=6, column=0, sticky="w", pady=3)
        self.smtp_email_entry = ttk.Entry(fields)
        self.smtp_email_entry.grid(row=6, column=1, sticky="ew", pady=3)

        self.smtp_pw_label = ttk.Label(fields, text="Gmail App Password:")
        self.smtp_pw_label.grid(row=7, column=0, sticky="w", pady=3)
        self.smtp_pw_entry = ttk.Entry(fields, show="*")
        self.smtp_pw_entry.grid(row=7, column=1, sticky="ew", pady=3)

        fields.columnconfigure(1, weight=1)

        self.host_status_var = tk.StringVar(value="")
        ttk.Label(self.host_frame, textvariable=self.host_status_var, style="Error.TLabel").pack(pady=(10, 0))

        btns = ttk.Frame(self.host_frame)
        btns.pack(pady=10)
        ttk.Button(btns, text="Back", command=self._show_home).pack(side="left")
        self.start_hosting_btn = ttk.Button(btns, text="Start Hosting", style="Accent.TButton", command=self.start_hosting)
        self.start_hosting_btn.pack(side="left", padx=(6, 0))

        self._toggle_host_verified_options()

    def _load_host_config_txt(self):
        filepath = self._pick("askopenfilename", title="Select Host Config TXT", filetypes=[("Text Files", "*.txt")], parent=self.root)
        if not filepath:
            return
        try:
            with open(filepath, "r") as f:
                lines = [l.strip() for l in f.readlines() if l.strip()]
            if len(lines) >= 3:
                self.domain_entry.delete(0, "end")
                self.domain_entry.insert(0, lines[0])
                self.smtp_email_entry.delete(0, "end")
                self.smtp_email_entry.insert(0, lines[1])
                self.smtp_pw_entry.delete(0, "end")
                self.smtp_pw_entry.insert(0, lines[2])
                self.is_verified_var.set(True)
                self._toggle_host_verified_options()
                messagebox.showinfo("Config Loaded", "Verification configurations loaded successfully.")
            else:
                messagebox.showerror("Error", "TXT file must contain at least 3 lines.")
        except Exception as e:
            messagebox.showerror("Error", f"Could not read file: {e}")

    def _toggle_host_verified_options(self):
        if self.is_verified_var.get():
            self.domain_label.grid()
            self.domain_entry.grid()
            self.smtp_email_label.grid()
            self.smtp_email_entry.grid()
            self.smtp_pw_label.grid()
            self.smtp_pw_entry.grid()
            if self.is_user_verified and not self.smtp_email_entry.get():
                self.smtp_email_entry.insert(0, self.user_email)
        else:
            self.domain_label.grid_remove()
            self.domain_entry.grid_remove()
            self.smtp_email_label.grid_remove()
            self.smtp_email_entry.grid_remove()
            self.smtp_pw_label.grid_remove()
            self.smtp_pw_entry.grid_remove()

    def _build_search_frame(self):
        self.search_frame = ttk.Frame(self.root, padding=16)

        header = ttk.Frame(self.search_frame)
        header.pack(fill="x")
        ttk.Label(header, text="Rooms on your network", font=("", 12, "bold")).pack(side="left")
        self.search_btn = ttk.Button(header, text="Refresh Search", command=self.search_rooms)
        self.search_btn.pack(side="right")

        self.search_status_var = tk.StringVar(value="")
        ttk.Label(self.search_frame, textvariable=self.search_status_var, style="Muted.TLabel").pack(anchor="w", pady=(4, 4))

        filter_frame = ttk.Frame(self.search_frame)
        filter_frame.pack(fill="x", pady=(0, 8))
        ttk.Label(filter_frame, text="Filter by name:").pack(side="left")
        self.room_filter_var = tk.StringVar()
        self.room_filter_var.trace_add("write", lambda *args: self._apply_filter())
        self.room_filter_entry = ttk.Entry(filter_frame, textvariable=self.room_filter_var)
        self.room_filter_entry.pack(side="left", fill="x", expand=True, padx=(6, 0))

        list_container = ttk.Frame(self.search_frame)
        list_container.pack(fill="both", expand=True)

        self.load_more_btn = ttk.Button(list_container, text="Load 25 More", command=self._load_more_rooms)

        list_box_frame = ttk.Frame(list_container)
        list_box_frame.pack(fill="both", expand=True, side="top", pady=(0, 4))
        self.rooms_listbox = tk.Listbox(list_box_frame, activestyle="dotbox")
        self.rooms_listbox.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(list_box_frame, command=self.rooms_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.rooms_listbox.configure(yscrollcommand=scrollbar.set)
        self.rooms_listbox.bind("<Double-Button-1>", lambda e: self.select_room())

        ip_frame = ttk.Frame(self.search_frame)
        ip_frame.pack(fill="x", pady=(8, 0))
        ttk.Label(ip_frame, text="Can't see a room? Host's IP:").pack(side="left")
        self.direct_ip_var = tk.StringVar()
        direct_entry = ttk.Entry(ip_frame, textvariable=self.direct_ip_var, width=16)
        direct_entry.pack(side="left", padx=(6, 0))
        direct_entry.bind("<Return>", lambda e: self.find_room_by_ip())
        ttk.Button(ip_frame, text="Find", command=self.find_room_by_ip).pack(side="left", padx=(6, 0))

        btns = ttk.Frame(self.search_frame)
        btns.pack(fill="x", pady=(10, 0))
        ttk.Button(btns, text="Back", command=self._show_home).pack(side="left")
        ttk.Button(btns, text="Join Selected Room", style="Accent.TButton", command=self.select_room).pack(side="right")

    def _build_join_frame(self):
        self.join_frame = ttk.Frame(self.root, padding=20)

        self.join_room_label_var = tk.StringVar(value="")
        ttk.Label(self.join_frame, textvariable=self.join_room_label_var, font=("", 12, "bold")).pack(anchor="w", pady=(0, 12))

        fields = ttk.Frame(self.join_frame)
        fields.pack(fill="x")

        self.pw_label = ttk.Label(fields, text="Room password:")
        self.pw_label.grid(row=0, column=0, sticky="w", pady=4)
        self.pw_entry = ttk.Entry(fields, show="*")
        self.pw_entry.grid(row=0, column=1, sticky="ew", pady=4)

        self.join_email_label = ttk.Label(fields, text="Your Email (2FA):")
        self.join_email_label.grid(row=1, column=0, sticky="w", pady=4)
        self.join_email_entry = ttk.Entry(fields)
        self.join_email_entry.grid(row=1, column=1, sticky="ew", pady=4)

        ttk.Label(fields, text="Your username:").grid(row=2, column=0, sticky="w", pady=4)
        self.username_entry = ttk.Entry(fields)
        self.username_entry.grid(row=2, column=1, sticky="ew", pady=4)

        fields.columnconfigure(1, weight=1)

        self.join_status_var = tk.StringVar(value="")
        ttk.Label(self.join_frame, textvariable=self.join_status_var, style="Error.TLabel").pack(pady=(10, 0))

        btns = ttk.Frame(self.join_frame)
        btns.pack(pady=10)
        ttk.Button(btns, text="Back", command=self._show_search).pack(side="left")
        self.confirm_join_btn = ttk.Button(btns, text="Join Room", style="Accent.TButton", command=self.confirm_join)
        self.confirm_join_btn.pack(side="left", padx=(6, 0))

    def _build_chat_frame(self):
        self.chat_frame = ttk.Frame(self.root)
        self.retry_paths = {}

        header = ttk.Frame(self.chat_frame, padding=(10, 6))
        header.pack(fill="x")
        self.leave_btn = ttk.Button(header, text="Leave", command=self.leave_room)
        self.leave_btn.pack(side="right")
        self.menu_btn = ttk.Button(header, text="☰ Menu", command=self._open_main_menu)
        self.menu_btn.pack(side="right", padx=(0, 6))
        self.header_var = tk.StringVar(value="")
        ttk.Label(header, textvariable=self.header_var, font=("", 10, "bold")).pack(side="left")

        # Pinned message and search bar: only shown when needed
        self.top_bars = ttk.Frame(self.chat_frame, padding=(10, 0))
        self.top_bars.pack(fill="x")
        self.pin_var = tk.StringVar()
        self.pin_bar = ttk.Frame(self.top_bars)
        self.unpin_btn = ttk.Button(self.pin_bar, text="✕ Unpin", style="Small.TButton", command=lambda: self._send("/unpin"))
        pin_label = ttk.Label(self.pin_bar, textvariable=self.pin_var, style="Pin.TLabel", padding=(10, 5), cursor="hand2")
        pin_label.pack(side="left", fill="x", expand=True)
        pin_label.bind("<Button-1>", lambda e: self.pinned and self._jump_to(self.pinned["id"]))
        self.timer_var = tk.StringVar()
        self.timer_bar = ttk.Label(self.top_bars, textvariable=self.timer_var, style="Pin.TLabel", padding=(10, 5), font=("", 10, "bold"))
        self.live_bar = ttk.Frame(self.top_bars)
        self.live_var = tk.StringVar()
        self.live_leave_btn = ttk.Button(self.live_bar, text="Leave", style="Small.TButton", command=self.leave_live)
        self.live_leave_btn.pack(side="right", padx=(6, 0))
        ttk.Button(self.live_bar, text="Open", style="Small.TButton", command=self.open_live).pack(side="right", padx=(6, 0))
        ttk.Label(self.live_bar, textvariable=self.live_var, style="Pin.TLabel", padding=(10, 5), font=("", 10, "bold")).pack(side="left", fill="x", expand=True)
        self.search_bar = ttk.Frame(self.top_bars, padding=(0, 4))
        ttk.Label(self.search_bar, text="Find:").pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *a: self._run_search())
        self.search_entry = ttk.Entry(self.search_bar, textvariable=self.search_var)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=6)
        self.search_entry.bind("<Return>", lambda e: self._step_search(-1))
        self.search_entry.bind("<Escape>", lambda e: self.close_search())
        self.search_count_var = tk.StringVar()
        ttk.Label(self.search_bar, textvariable=self.search_count_var, style="Muted.TLabel").pack(side="left", padx=(0, 6))
        ttk.Button(self.search_bar, text="▲", width=3, style="Small.TButton", command=lambda: self._step_search(-1)).pack(side="left")
        ttk.Button(self.search_bar, text="▼", width=3, style="Small.TButton", command=lambda: self._step_search(1)).pack(side="left", padx=2)
        ttk.Button(self.search_bar, text="✕", width=3, style="Small.TButton", command=self.close_search).pack(side="left")
        self.search_hits, self.search_pos = [], 0

        # The message box is packed before the chat, so it stays visible in a small window
        bottom = ttk.Frame(self.chat_frame, padding=(10, 0, 10, 8))
        bottom.pack(side="bottom", fill="x")
        self.typing_var = tk.StringVar()
        ttk.Label(bottom, textvariable=self.typing_var, style="Muted.TLabel", font=("", 8, "italic")).pack(anchor="w")
        self.compose_bar = ttk.Frame(bottom)
        self.compose_var = tk.StringVar()
        ttk.Button(self.compose_bar, text="✕", width=3, style="Small.TButton", command=self._cancel_compose).pack(side="right")
        ttk.Label(self.compose_bar, textvariable=self.compose_var, style="Link.TLabel").pack(side="left")
        self.voice_bar = ttk.Frame(bottom)
        self.voice_var = tk.StringVar()
        ttk.Button(self.voice_bar, text="✕", width=3, style="Small.TButton", command=self.cancel_voice).pack(side="right")
        ttk.Button(self.voice_bar, text="Send voice message", style="Small.TButton", command=self.send_voice).pack(side="right", padx=4)
        ttk.Label(self.voice_bar, textvariable=self.voice_var, style="Error.TLabel").pack(side="left")
        self.entry_frame = entry_frame = ttk.Frame(bottom)
        entry_frame.pack(fill="x")
        self.icons, self.icon_buttons = {}, {}
        for icon, command in (("clip", self.share_files), ("smile", self.open_emoji), ("camera", self.open_camera), ("mic", self.voice_button)):
            self.icon_buttons[icon] = ttk.Button(entry_frame, command=command)
            self.icon_buttons[icon].pack(side="left", padx=(0, 6 if icon == "mic" else 4))
        self.icon_buttons["mic"].bind("<Button-3>", lambda e: self.open_microphones())
        ttk.Button(entry_frame, text="Send", style="Accent.TButton", command=self.send_message).pack(side="right", padx=(6, 0))
        self.pop = None            # the small chat window
        self.msg_entry = self.main_entry = tk.Text(entry_frame, height=1, width=20, wrap="word", undo=True, padx=8, pady=6, relief="flat", highlightthickness=1)
        self.msg_entry.pack(side="left", fill="x", expand=True)
        self._bind_entry(self.msg_entry)

        body = ttk.Frame(self.chat_frame, padding=(10, 4, 10, 4))
        body.pack(fill="both", expand=True)
        side = ttk.Frame(body, width=190)
        side.pack(side="right", fill="y", padx=(8, 0))
        side.pack_propagate(False)
        self.online_var = tk.StringVar(value="Online")
        ttk.Label(side, textvariable=self.online_var, font=("", 10, "bold")).pack(anchor="w", pady=(0, 4))
        self.user_list = tk.Listbox(side, activestyle="none", relief="flat", highlightthickness=0, exportselection=False)
        self.user_list.pack(fill="both", expand=True)
        for ev in ("<Button-3>", "<Button-2>", "<Control-Button-1>"):
            self.user_list.bind(ev, self._user_menu)
        self.user_list.bind("<Double-Button-1>", self._user_double_click)
        ttk.Label(side, text="Right-click a name for options", style="Muted.TLabel", font=("", 8)).pack(anchor="w", pady=(4, 0))
        self.groups_btn = ttk.Button(side, text="Group chats", style="Small.TButton", command=self.open_groups)
        self.groups_btn.pack(fill="x", pady=(6, 0))
        self.control_btn = ttk.Button(side, text="Server Settings", style="Small.TButton", command=self.open_control)

        chat_wrap = ttk.Frame(body)
        chat_wrap.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(chat_wrap)
        scroll.pack(side="right", fill="y")
        self.chat_box = tk.Text(chat_wrap, state="disabled", wrap="word", width=20, relief="flat", padx=10, pady=8,
                                highlightthickness=0, cursor="arrow", spacing1=2, spacing3=2)
        self.chat_box.pack(side="left", fill="both", expand=True)
        self.chat_box.configure(state="normal")
        self.chat_box.insert("1.0", "😀")
        self.emoji_columns = int(self.chat_box.index("end-1c").split(".")[1])
        self.chat_box.delete("1.0", "end")
        self.chat_box.configure(state="disabled")
        scroll.configure(command=self.chat_box.yview)

        def on_scroll(lo, hi):
            scroll.set(lo, hi)
            height = self.chat_box.winfo_height()
            resized, self.chat_height = height != self.chat_height, height
            if float(hi) > 0.999:
                self.jump_btn.place_forget()
                self.at_bottom = True
            elif resized and self.at_bottom:       # keep showing the newest message when the box changes size
                self.root.after_idle(self.chat_box.see, "end")
            else:
                self.at_bottom = False
        self.chat_height, self.at_bottom = 0, True
        self.chat_box.configure(yscrollcommand=on_scroll)
        self.jump_btn = ttk.Button(chat_wrap, text="▼ New messages", style="Accent.TButton",
                                   command=lambda: self.chat_box.see("end"))
        self.chat_box.bind("<ButtonRelease-1>", self._on_chat_click)
        for ev in ("<Button-3>", "<Button-2>", "<Control-Button-1>"):
            self.chat_box.bind(ev, self._message_menu)
        self.chat_box.tag_bind("link", "<Enter>", lambda e: e.widget.configure(cursor="hand2"))
        self.chat_box.tag_bind("link", "<Leave>", lambda e: e.widget.configure(cursor="arrow"))

    def _hide_all(self):
        for frame in (self.home_frame, self.host_frame, self.search_frame, self.join_frame, self.chat_frame):
            frame.pack_forget()

    def _show_home(self):
        self._hide_all()
        self.host_status_var.set("")
        self.home_frame.pack(fill="both", expand=True)

    def _show_host(self):
        self._hide_all()
        self.host_status_var.set("")
        self.host_frame.pack(fill="both", expand=True)

    def _enter_search(self):
        self._hide_all()
        self.search_frame.pack(fill="both", expand=True)
        self.search_rooms()

    def _show_search(self):
        self._hide_all()
        self.search_frame.pack(fill="both", expand=True)

    def _show_join(self):
        self._hide_all()
        self.join_frame.pack(fill="both", expand=True)

    def _show_chat(self):
        self._hide_all()
        self.leave_btn.configure(text="Close Room" if self.is_host else "Leave")
        self.chat_frame.pack(fill="both", expand=True)
        self.msg_entry.focus_set()

    # ------------------------------------------------------------------
    #  Themes
    # ------------------------------------------------------------------
    def set_theme(self, n):
        self.ui_mode = n
        self.settings["ui_mode"] = n
        self.settings.save()
        self._apply_ui_theme()

    def _apply_ui_theme(self):
        t = self.theme = THEMES[self.ui_mode]
        size = self.settings["font_size"]
        family = "Consolas" if t["mono"] else tkfont.nametofont("TkDefaultFont").actual("family")
        if t["mono"] and os.name != "nt":
            family = "DejaVu Sans Mono"
        self.chat_font = (family, size)
        bold = (family, size, "bold")

        st = self.style
        st.configure(".", background=t["bg"], foreground=t["fg"], fieldbackground=t["field"], bordercolor=t["panel"],
                     lightcolor=t["panel"], darkcolor=t["panel"], troughcolor=t["panel"], focuscolor=t["accent"],
                     insertcolor=t["fg"], selectbackground=t["accent"], selectforeground=t["accent_fg"], arrowcolor=t["fg"])
        st.configure("TButton", background=t["panel"], foreground=t["fg"], padding=(10, 5), relief="flat")
        st.map("TButton", background=[("disabled", t["bg"]), ("active", t["field"])], foreground=[("disabled", t["muted"])])
        st.configure("Small.TButton", padding=(6, 2), width=-3)
        st.configure("SmallAccent.TButton", padding=(6, 2), background=t["accent"], foreground=t["accent_fg"], width=-3)
        st.map("SmallAccent.TButton", background=[("active", t["accent"])])
        st.configure("Accent.TButton", background=t["accent"], foreground=t["accent_fg"], font=("", 10, "bold"))
        st.map("Accent.TButton", background=[("disabled", t["panel"]), ("active", t["accent"])],
               foreground=[("disabled", t["muted"])])
        link = t["info"]
        st.configure("Muted.TLabel", foreground=t["muted"])
        st.configure("Link.TLabel", foreground=link)
        st.configure("Error.TLabel", foreground=t["leave"])
        st.configure("Pin.TLabel", background=t["panel"], foreground=t["fg"])
        st.configure("TLabelframe", background=t["bg"], bordercolor=t["muted"])
        st.configure("TLabelframe.Label", background=t["bg"], foreground=t["fg"])
        st.configure("Horizontal.TProgressbar", background=t["accent"])
        st.configure("TCheckbutton", indicatorbackground=t["field"], indicatorforeground=t["fg"])
        st.map("TCheckbutton", background=[("active", t["bg"])], foreground=[("disabled", t["muted"])],
               indicatorbackground=[("selected", t["accent"])], indicatorforeground=[("selected", t["accent_fg"])])
        st.configure("Vertical.TScrollbar", background=t["panel"])
        st.map("Vertical.TScrollbar", background=[("active", t["accent"]), ("disabled", t["bg"])])
        for w in ("TCombobox", "TSpinbox"):
            st.map(w, fieldbackground=[("readonly", t["field"])], foreground=[("readonly", t["fg"])],
                   selectbackground=[("readonly", t["field"])], selectforeground=[("readonly", t["fg"])])
        self.root.option_add("*TCombobox*Listbox.background", t["field"])
        self.root.option_add("*TCombobox*Listbox.foreground", t["fg"])

        self.root.configure(bg=t["bg"])
        for lbl, colour in zip(self.title_labels, ("#FFD43B" if self.ui_mode not in (1, 2, 4) else "#C99700", t["muted"], link)):
            lbl.configure(bg=t["bg"], fg=colour)
        for lb in (self.user_list, self.rooms_listbox):
            lb.configure(bg=t["field"] if lb is self.rooms_listbox else t["panel"], fg=t["fg"],
                         selectbackground=t["accent"], selectforeground=t["accent_fg"], highlightthickness=0, relief="flat")
        self.main_entry.configure(bg=t["field"], fg=t["fg"], insertbackground=t["fg"], font=self.chat_font,
                                  highlightbackground=t["panel"], highlightcolor=t["accent"], selectbackground=t["accent"])

        box = self.chat_box
        box.configure(bg=t["chat_bg"], fg=t["chat_fg"], font=self.chat_font, selectbackground=t["accent"],
                      selectforeground=t["accent_fg"], inactiveselectbackground=t["accent"])
        for tag, key in (("join", "join"), ("leave", "leave"), ("alert", "alert"), ("op", "op"), ("afk", "afk"),
                         ("info", "info"), ("private", "private")):
            box.tag_configure(tag, foreground=t[key], font=bold)
        box.tag_configure("name", font=bold)
        names = t["names"] or (t["chat_fg"],)
        for i in range(8):
            box.tag_configure(f"name{i}", foreground=names[i % len(names)], font=bold)
        for colour, pair in NAME_COLOURS.items():
            box.tag_configure("name-" + colour, foreground=pair[_is_dark(t["chat_bg"])] if t["names"] and self.ui_mode != 5 else names[0], font=bold)
        box.tag_configure("ver", foreground=t["ver"])
        box.tag_configure("muted", foreground=t["muted"])
        box.tag_configure("quote", foreground=t["muted"], font=(family, max(7, size - 1), "italic"), lmargin1=24, lmargin2=24)
        box.tag_configure("indent", lmargin1=24, lmargin2=24)
        box.tag_configure("me", font=(family, size, "italic"))
        box.tag_configure("bold", font=bold)
        box.tag_configure("code", font=("Consolas" if os.name == "nt" else "DejaVu Sans Mono", size), background=t["code_bg"])
        box.tag_configure("chip", background=t["code_bg"])
        box.tag_configure("bar", foreground=t["accent"])
        box.tag_configure("url", foreground=link, underline=True)
        box.tag_configure("highlight", background=t["hl_bg"], foreground=t["hl_fg"])
        box.tag_configure("announcement", background=t["ann_bg"], foreground=t["ann_fg"], font=(family, size + 1, "bold"))
        box.tag_configure("found", background=t["accent"], foreground=t["accent_fg"])
        self._show_system_chat()
        self._show_icons()
        self._theme_pop()
        box.tag_raise("found")
        box.tag_raise("sel")
        self._show_users()
        for w in self.root.winfo_children():
            if isinstance(w, tk.Toplevel):
                w.configure(bg=t["bg"])
        self.root.after_idle(self._dark_title_bar, self.root)

    def _dark_title_bar(self, win):
        """Match the Windows title bar to dark themes (ignored where it isn't supported)."""
        if os.name != "nt":
            return
        try:
            r, g, b = (int(self.theme["bg"][i:i + 2], 16) for i in (1, 3, 5))
            value = ctypes.c_int(1 if r + g + b < 380 else 0)
            hwnd = ctypes.windll.user32.GetParent(ctypes.c_void_p(win.winfo_id()))
            ctypes.windll.dwmapi.DwmSetWindowAttribute(ctypes.c_void_p(hwnd), 20, ctypes.byref(value), 4)
        except Exception:
            pass

    def _popup(self, title, geometry=None):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.configure(bg=self.theme["bg"])
        if geometry:
            win.geometry(geometry)
        win.after(10, lambda: win.winfo_exists() and self._dark_title_bar(win))
        return win

    def _menu(self, parent=None):
        t = self.theme
        return tk.Menu(parent or self.root, tearoff=0, bg=t["panel"], fg=t["fg"], activebackground=t["accent"],
                       activeforeground=t["accent_fg"], disabledforeground=t["muted"])

    # ------------------------------------------------------------------
    #  Drawing the chat
    # ------------------------------------------------------------------
    def _name_tag(self, m):
        if m.get("col") in NAME_COLOURS:
            return "name-" + m["col"]
        return "op" if m["op"] else f"name{zlib.crc32(m['user'].lower().encode('utf-8')) % 8}"

    def _mentions_me(self, text):
        return bool(self.my_username and re.search(r"@" + re.escape(self.my_username) + r"(?!\w)", text, re.IGNORECASE))

    _FORMAT = re.compile(r"```(?:\w*\n)?(.+?)```|`([^`\n]+)`|\*\*([^*\n]+)\*\*|(https?://[^\s<>\"]+)", re.DOTALL)

    def _format_text(self, text, base):
        """Split text into pieces for links, **bold**, `code` and ```code blocks```."""
        out, pos = [], 0
        for m in self._FORMAT.finditer(text):
            if m.start() > pos:
                out.append((text[pos:m.start()], base))
            if m.group(1) is not None or m.group(2) is not None:
                out.append(((m.group(1) or m.group(2)).strip("\n") or " ", base + ("code",)))
            elif m.group(3) is not None:
                out.append((m.group(3), base + ("bold",)))
            else:
                url = m.group(4)
                tail = url[len(url.rstrip(".,;:!?)'")):]
                url = url[:len(url) - len(tail)] if tail else url
                out.append((url, base + ("url", "link", "act|url|" + url)))
                if tail:
                    out.append((tail, base))
            pos = m.end()
        out.append((text[pos:], base))
        return [(s, tags) for s, tags in out if s]

    def _message_pieces(self, m):
        """[(text or image, tags)] for one numbered message."""
        mid = m["id"]
        out = []
        if m["reply"]:
            r = m["reply"]
            out.append((f"↪ {r['user']}: {r['text']}\n", ("quote", "link", f"act|jump|{r['id']}")))
        out.append((f"[{m['time']}] ", ("muted",)))
        base = ("highlight",) if self._mentions_me(m["text"]) or m["all"] else (("ver",) if m["ver"] else ())
        name = (("★ " if m["op"] else "") + m["user"], (self._name_tag(m),))
        if m["kind"] == "me":
            out += [("* ", ("muted",)), name, (" ", ())] + self._format_text(m["text"], base + ("me",))
        elif m["kind"] == "file":
            f = m["file"]
            out += [name, (" shared ", ()), (f["name"], ("bold",)), (f"  ({human_size(f['size'])}, ID {f['fid']})  ", ("muted",))]
            if f["gone"]:
                out.append(("no longer available", ("muted",)))
            elif m["uid"] == self.my_uid:
                out.append(("[Stop sharing]", ("url", "link", f"act|unshare|{f['fid']}")))
            else:
                out.append(("[Download]", ("url", "link", f"act|download|{f['fid']}")))
            if not f["gone"] and f["name"].lower().endswith(".mp3"):
                out += [("  ", ()), ("[▶ Play / ■ Stop]", ("url", "link", f"act|song|{f['fid']}"))]
            img = self._thumb(m)
            if img:
                out += [("\n", ()), (img, ("indent",))]
        elif m["kind"] == "photo":
            out += [name, (": ", ())] + self._format_text(m["text"], base)
            link = ("indent", "link", f"act|photo|{mid}")
            if self.thumbs.get(mid):
                out += [("\n", ()), (self.thumbs[mid], link)]
            elif self.photo_errors.get(mid):
                out.append((f"  [picture: {self.photo_errors[mid]}]", ("muted",)))
            else:
                out.append(("  [picture is loading...]", ("muted",)))
        elif m["kind"] == "voice":
            v = m["voice"]
            secs = max(1, round(v["secs"]))
            out += [name, ("  ", ()), ("[▶ Play]", ("url", "link", f"act|voice|{mid}")), (f"  {v['bars']}", ("bar",)),
                    (f"  {secs // 60}:{secs % 60:02d}", ("muted",))]
        elif m["kind"] == "game":
            t = m["table"]
            alone = TABLE_GAMES[t["game"]][1] == 1
            what = (" played " if t["state"] == "over" else " is playing ") if alone else " created a game of "
            out += [name, (what, ()), (TABLE_GAMES[t["game"]][0], ("bold",)),
                    ("  " if alone else "   (finished)" if t["state"] == "over" else
                     f"   {', '.join(t['players'])} ({len(t['players'])}/{t['max']})  ", ("muted",))]
            links = []
            if t["state"] != "over":
                seated = self.my_username in t["players"]
                if not seated and len(t["players"]) < t["max"]:
                    links.append(("[Join]", "join"))
                if t["game"] not in GAME_NAMES:
                    links.append(("[Open]" if seated else "[Watch]", "watch"))
            for label, action in links:
                out += [(label, ("url", "link", f"act|{action}|{t['gid']}")), ("  ", ())]
        elif m["kind"] == "poll":
            p = m["poll"]
            total = sum(p["counts"])
            out += [name, (" asks: ", ()), (m["text"], ("bold",)),
                    ("  (closed)" if p["closed"] else "  (click an option to vote)", ("muted",))]
            for i, (opt, n) in enumerate(zip(p["opts"], p["counts"]), 1):
                pct = round(100 * n / total) if total else 0
                filled = round(pct / 10)
                tags = ("indent",) if p["closed"] else ("indent", "link", f"act|vote|{mid}|{i}")
                out += [("\n", ()), (f"{i}. {opt}  ", tags), ("█" * filled, tags + ("bar",)),
                        ("░" * (10 - filled), tags + ("muted",)), (f"  {n} vote{'' if n == 1 else 's'}, {pct}%", tags + ("muted",))]
        else:
            out += [name, (": ", ())] + self._format_text(m["text"], base)
        if m["edited"]:
            out.append(("  (edited)", ("muted",)))
        if m["re"]:
            out += [("\n", ()), (" ", ("indent",))]
            for emoji, who in m["re"].items():
                out += [(f" {emoji} {len(who)} ", ("indent", "chip", "link", f"act|react|{mid}|{emoji}")), (" ", ("indent",))]
        out.append(("\n", ()))
        return out

    def _thumb(self, m):
        if m["id"] not in self.thumbs:
            b64 = (m.get("file") or {}).get("thumb")
            img = None
            if valid_thumbnail(b64):
                try:
                    img = tk.PhotoImage(master=self.root, data=b64)
                except tk.TclError:
                    img = None
            self.thumbs[m["id"]] = img
        return self.thumbs[m["id"]]

    _LINE_TAGS = (("SYS_JOIN:", "join"), ("SYS_LEAVE:", "leave"), ("SYS_ALERT:", "alert"), ("SYS_GAME:", "alert"), ("SYS_ROOM:", "alert"))

    def _line_pieces(self, text):
        """[(text, tags)] for a plain line from the server (alerts, lists, private messages)."""
        for prefix, tag in self._LINE_TAGS:
            if text.startswith(prefix):
                hide = ("routine",) if prefix in ("SYS_JOIN:", "SYS_LEAVE:", "SYS_ROOM:") else ()
                return [(text[len(prefix):] + "\n", (tag,) + hide)]
        if text.startswith("STATS:"):
            text = text[6:]
        if text.startswith("[ANNOUNCEMENT]"):
            return [(text + "\n", ("announcement",))]
        if re.match(r"\[\d\d:\d\d:\d\d\] \[PRIVATE", text):
            return self._format_text(text, ("private",)) + [("\n", ())]
        if text.startswith(("Error:", "KICKED:", "BANNED:")):
            return [(text + "\n", ("leave",))]
        m = re.match(r"\[[A-Z][A-Za-z ()0-9]*\]", text)
        if m:       # headings such as [Shared Files in Room]
            return [(m.group(0), ("info",)), (text[m.end():] + "\n", ())]
        m = re.match(r"  (/.+?) - ", text)
        if m:       # a line of /help
            return [("  " + m.group(1), ("bold",)), (text[m.end() - 3:] + "\n", ("muted",))]
        out = []
        for i, part in enumerate(text.split("(AFK)")):
            if i:
                out.append(("(AFK)", ("afk",)))
            if part:
                out.append((part, ()))
        return out + [("\n", ())]

    def _insert_pieces(self, index, pieces, entry_tag):
        box = self.chat_box
        box.configure(state="normal")
        box.mark_set("ins", index)
        for what, tags in pieces:
            if isinstance(what, str):
                box.insert("ins", what, tags + (entry_tag,))
            else:
                start = box.index("ins")
                box.image_create("ins", image=what, padx=4, pady=4)
                for tag in tags + (entry_tag,):
                    box.tag_add(tag, start)
        box.configure(state="disabled")

    def _add_entry(self, entry, pieces):
        at_bottom, pop_end = self.chat_box.yview()[1] > 0.99, self._pop_at_end()
        no = self.next_entry
        self.next_entry += 1
        self.entries[no] = entry
        if "msg" in entry:
            self.msg_entry_no[entry["msg"]] = no
        self._insert_pieces("end-1c", pieces, f"e|{no}")
        while len(self.entries) > 3000:
            self._delete_entry(next(iter(self.entries)))
        self._pop_follow(pop_end)
        if at_bottom:
            self.chat_box.see("end")
        elif self.settings["system_chat"] or not any("routine" in tags for _, tags in pieces):
            self.jump_btn.place(relx=0.5, rely=1.0, y=-10, anchor="s")

    def _delete_entry(self, no):
        entry = self.entries.pop(no, None)
        if entry is None:
            return
        mid = entry.get("msg")
        if mid is not None:
            self.msg_entry_no.pop(mid, None)
            self.messages.pop(mid, None)
            for store in (self.thumbs, self.photo_data, self.photo_errors):
                store.pop(mid, None)
        rng = self.chat_box.tag_ranges(f"e|{no}")
        if rng:
            self.chat_box.configure(state="normal")
            self.chat_box.delete(rng[0], rng[-1])
            self.chat_box.configure(state="disabled")
        self.chat_box.tag_delete(f"e|{no}")

    def _trigger_eject(self):
        level = self.eject_level
        if self.connected and self.sock:
            self._send(f"EJECT_BROADCAST:{level}:{time.strftime('%H:%M:%S')}")
        if level == 3:
            self.root.withdraw()
            self._on_close()
            return
        self.hidden_by_eject = True
        self.ejected_at = time.time()
        self.root.iconify()       # first of all, get off the screen
        self._close_popups()
        if level == 2:
            self.leave_room()

    def _close_popups(self):
        self._stop_ring()
        if self.live_in:
            self.leave_live()         # microphone, camera and sound off first of all
        self.cancel_voice()
        if self.mic_win and self.mic_win.winfo_exists() and self.mic_win.ui["rec"]:
            self.mic_win.ui["rec"].cancel()       # stop listening straight away
        if self.camera_win and self.camera_win.winfo_exists() and self.camera_win.ui["cam"]:
            self.camera_win.ui["cam"].stopping.set()      # and turn the camera off
        self.tables = {}
        for w in list(self.root.winfo_children()):
            if isinstance(w, tk.Toplevel):
                w.destroy()
        self.toast = self.transfers_win = self.settings_win = self.board = self.board_canvas = self.board_edit = None
        for gid in list(self.games):
            self.games.pop(gid)
            self._send(f"/ttt_quit {gid}")
        Player.stop()

    def _register_eject_tap(self, source, when=None):
        """Counts one physical tap. Must run on the Tk main thread."""
        now = when or time.time()
        attr = "last_key_time" if source == "tk" else "_last_global_key_time_inst"
        last = getattr(self, attr, 0)
        setattr(self, attr, now)
        if now - last < 0.6 and self.eject_level > 0:
            # Debounce: the in-app and system-wide listeners can both see the same tap
            if now - self._last_eject_time > 1.0:
                self._last_eject_time = now
                setattr(self, attr, 0)
                self._trigger_eject()
                return True
        return False

    def _check_keypress(self, event):
        # Ignore auto-repeat: holding the key down must not count as a double-tap
        if self._tk_key_down:
            return "break"
        self._tk_key_down = True
        if self._register_eject_tap("tk"):
            return "break"

    def _on_eject_key_release(self, event):
        self._tk_key_down = False

    def _on_global_keyrelease(self, key):
        if self._is_eject_key(key):
            self._global_key_down = False
        elif self._is_talk_key(key) or self.talk_down and self.talk_code and self._key_code(key) == self.talk_code:
            self.event_queue.put(("talk_key", False))

    @staticmethod
    def _key_code(key):
        """The system's number for a key from pynput, or 0."""
        return getattr(getattr(key, "value", key), "vk", None) or 0

    def _is_eject_key(self, key):
        return (getattr(key, "name", None) or "").lower() in EJECT_KEYS[self.eject_key][1]

    def _on_global_keypress(self, key):
        # Runs on pynput's thread: never touch Tk here, hand off via the queue instead.
        try:
            if self._is_eject_key(key):
                if self._global_key_down:
                    return  # auto-repeat
                self._global_key_down = True
                self.event_queue.put(("eject_tap", ("global", time.time())))
            elif not self.talk_down and self._is_talk_key(key):
                self.event_queue.put(("talk_key", (self._key_code(key),)))
        except Exception:
            pass

    def _append_chat(self, text, quiet=False):
        """Show a plain line (not a numbered message)."""
        for line in text.rstrip("\n").split("\n"):
            if not self._record_dm(line):
                continue
            self._add_entry({"line": line}, self._line_pieces(line))
            if quiet:
                continue
            m = re.match(r"\[\d\d:\d\d:\d\d\] \[PRIVATE (?:-> HOST )?from ([^\]]+)\] (.*)", line)
            if m:
                self._notify(f"Private message from {m.group(1)}", m.group(2), important=True)
            elif line.startswith("[ANNOUNCEMENT]"):
                self._notify("Announcement", line[14:].strip(), important=True)

    def _note(self, text):
        self._append_chat(f"SYS_ALERT:** {text} **", quiet=True)

    def _show_message(self, m):
        if m["id"] in self.messages:
            self._update_message(m)
            return
        if m["uid"] in self.ignored:
            return
        self.messages[m["id"]] = m
        self._add_entry({"msg": m["id"]}, self._message_pieces(m))
        if m["kind"] == "photo":
            self._want_photo(m["id"])
        self.typing.pop(m["user"], None)
        if m["uid"] != self.my_uid and not m.get("old"):
            replied = bool(m["reply"] and m["reply"]["id"] in self.messages
                           and self.messages[m["reply"]["id"]]["uid"] == self.my_uid)
            what = {"file": f"shared {message_label(m)}", "voice": "sent a voice message", "photo": "sent a picture",
                    "game": "started a game"}.get(m["kind"], m["text"])
            self._notify(m["user"], what, important=replied or m["all"] or self._mentions_me(m["text"]))

    def _update_message(self, m):
        no = self.msg_entry_no.get(m["id"])
        if no is None:
            return
        at_bottom, pop_end = self.chat_box.yview()[1] > 0.99, self._pop_at_end()
        self.messages[m["id"]] = m
        tag = f"e|{no}"
        rng = self.chat_box.tag_ranges(tag)
        start = str(rng[0])
        self.chat_box.configure(state="normal")
        self.chat_box.delete(rng[0], rng[-1])
        self._insert_pieces(start, self._message_pieces(m), tag)
        self._pop_follow(pop_end)
        if at_bottom:
            self.chat_box.see("end")

    def _clear_chat_screen(self):
        self.entries.clear()
        self.messages.clear()
        self.msg_entry_no.clear()
        for store in (self.thumbs, self.photo_data, self.photo_errors):
            for mid in [i for i in store if i not in self.group_msgs]:
                del store[mid]
        self.photo_queue.clear()
        self.photo_busy = None
        for mid, m in self.group_msgs.items():
            if m["kind"] == "photo":
                self._want_photo(mid)
        self.chat_box.configure(state="normal")
        self.chat_box.delete("1.0", "end")
        for tag in self.chat_box.tag_names():
            if tag.startswith(("e|", "act|")):
                self.chat_box.tag_delete(tag)
        self.chat_box.configure(state="disabled")
        self.jump_btn.place_forget()

    def _jump_to(self, mid):
        rng = self.chat_box.tag_ranges(f"e|{self.msg_entry_no.get(mid)}")
        if not rng:
            self._note("That message is no longer on your screen")
            return
        self.chat_box.see(rng[0])
        if self._popped_out():
            self.pop.ui["box"].see(rng[0])
        self.chat_box.tag_add("found", rng[0], rng[-1])
        self.root.after(1200, lambda: self.chat_box.tag_remove("found", "1.0", "end"))

    # ------------------------------------------------------------------
    #  Clicking and right-clicking
    # ------------------------------------------------------------------
    def _on_chat_click(self, event):
        box = event.widget if isinstance(getattr(event, "widget", None), tk.Text) else self.chat_box
        if box.tag_ranges("sel"):
            return      # the user was selecting text
        for tag in box.tag_names(f"@{event.x},{event.y}"):
            if not tag.startswith("act|"):
                continue
            action, _, arg = tag[4:].partition("|")
            if action == "group":
                self._join_group(int(arg))
                return
            if action == "url":
                webbrowser.open(arg)
            elif action == "jump":
                self._jump_to(int(arg))
            elif action in ("download", "unshare"):
                self._send(f"/{action} {arg}")
            elif action in ("vote", "react"):
                self._send(f"/{action} " + arg.replace("|", " "))
            elif action in ("join", "watch"):
                self._send(f"/table_{action} {arg}")
            elif action == "photo":
                self.open_photo(int(arg))
            elif action == "voice":
                self.play_voice(int(arg))
            elif action == "song":
                self.song_clicked(int(arg))
            elif action == "board":
                self.open_board()
            elif action == "live":
                self.join_live(int(arg))
            elif action == "ttt":
                self._send(f"/ttt_accept {arg}")
            return

    def _message_menu(self, event):
        menu = self._menu()
        mid = None
        box = event.widget if isinstance(getattr(event, "widget", None), tk.Text) else self.chat_box
        self.msg_entry = self.pop.ui["entry"] if self._popped_out() and box is self.pop.ui["box"] else self.main_entry      # reply where you clicked
        for tag in box.tag_names(f"@{event.x},{event.y}"):
            if tag.startswith("e|"):
                mid = self.entries.get(int(tag[2:]), {}).get("msg")
        if box.tag_ranges("sel"):
            menu.add_command(label="Copy selected text", command=lambda: self._copy(box.get("sel.first", "sel.last")))
        m = self.messages.get(mid)
        if m:
            mine, admin = m["uid"] == self.my_uid, self._am_admin()
            menu.add_command(label="Reply", command=lambda: self._set_compose("reply", mid))
            react = self._menu(menu)
            for e in REACTIONS:
                react.add_command(label=e, command=lambda e=e: self._send(f"/react {mid} {e}"))
            menu.add_cascade(label="React", menu=react)
            if m["text"]:
                menu.add_command(label="Copy text", command=lambda: self._copy(m["text"]))
            menu.add_command(label=f"Copy message number (#{mid})", command=lambda: self._copy(str(mid)))
            if mine and m["kind"] in ("chat", "me"):
                menu.add_command(label="Edit", command=lambda: self._set_compose("edit", mid))
            if m["kind"] == "poll" and not m["poll"]["closed"] and (mine or admin):
                menu.add_command(label="Close poll", command=lambda: self._send(f"/endpoll {mid}"))
            if self._can("pin"):
                pinned = self.pinned and self.pinned["id"] == mid
                menu.add_command(label="Unpin" if pinned else "Pin to top", command=lambda: self._send("/unpin" if pinned else f"/pin {mid}"))
            if mine or self._can("moderate"):
                menu.add_command(label="Delete", command=lambda: self._send(f"/delete {mid}"))
            if not mine:
                menu.add_separator()
                menu.add_command(label=f"Private message {m['user']}", command=lambda: self.open_dm(m["user"]))
        if menu.index("end") is not None:
            menu.tk_popup(event.x_root, event.y_root)
        return "break"

    def _am_admin(self):
        return any(u["uid"] == self.my_uid and (u["op"] or u["host"]) for u in self.users)

    def _user_at(self, event):
        i = self.user_list.nearest(event.y)
        return self.users[i] if 0 <= i < len(self.users) else None

    def _user_double_click(self, event):
        u = self._user_at(event)
        if u and u["uid"] != self.my_uid:
            self.open_dm(u["name"])

    def _warned(self, u):
        """'2 warnings', or nothing. Only operators get to know the numbers."""
        n = self.warns.get(str(u["uid"]), 0)
        return f"{n} warning{'' if n == 1 else 's'}" if n else ""

    def _ask_warning(self, name, parent=None):
        why = simpledialog.askstring("Warn", f"Why are you warning {name}?\nThey see this once, in a window on their screen.", parent=parent or self.root)
        if why and why.strip():
            self._send(f"/warn {name} {' '.join(why.split())}")

    def _show_warning(self, d):
        if self.hidden_by_eject:
            self.warnings_waiting.append(d)        # shown when this person is back
            return
        win = self._popup("Warning")
        win.resizable(False, False)
        box = ttk.Frame(win, padding=22)
        box.pack()
        ttk.Label(box, text="⚠ You have been warned", style="Error.TLabel", font=("", 15, "bold")).pack()
        ttk.Label(box, text=d["why"], wraplength=360, justify="center", font=("", 12)).pack(pady=(12, 6))
        ttk.Label(box, text=f"From {d['by']}", style="Muted.TLabel").pack()
        ttk.Button(box, text="OK", style="Accent.TButton", command=win.destroy).pack(pady=(16, 0))
        win.attributes("-topmost", True)
        win.update_idletasks()
        w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        win.geometry(f"+{(win.winfo_screenwidth() - w) // 2}+{(win.winfo_screenheight() - h) // 3}")

    def _user_menu(self, event):
        u = self._user_at(event)
        if not u:
            return "break"
        name = u["name"]
        menu = self._menu()
        add = lambda label, line: menu.add_command(label=label, command=lambda: self._send(line))
        add("Info", f"/info {name}")
        if u["uid"] == self.my_uid:
            add("Come back from AFK" if u["afk"] else "Go AFK", "/afk")
            menu.add_command(label="Set status", command=lambda: self._prefill("/status "))
            menu.add_command(label="Change name", command=lambda: self._prefill("/nick "))
        else:
            menu.add_command(label="Private message", command=lambda: self.open_dm(name))
            if self._can("calls"):
                menu.add_command(label="Call", command=lambda: self.call(name))
            if self.groups:
                invite = self._menu(menu)
                for g in self.groups.values():
                    invite.add_command(label=g["name"], command=lambda n=g["gid"]: self._group("invite", n, to=[u["uid"]]))
                menu.add_cascade(label="Invite to group chat", menu=invite)
            menu.add_command(label="Mention", command=lambda: self.msg_entry.insert("insert", f"@{name} "))
            if self._can("nudge"):
                add("Nudge", f"/nudge {name}")
            if self._can("games"):
                play = self._menu(menu)
                for game, (title, seats) in TABLE_GAMES.items():
                    if seats > 1:
                        play.add_command(label=title, command=lambda g=game: self._send(f"/game {g} {name}"))
                menu.add_cascade(label="Play", menu=play)
            hidden = u["uid"] in self.ignored
            menu.add_command(label="Stop ignoring" if hidden else "Ignore", command=lambda: self._set_ignored(name, not hidden))
            if not u["host"] and (self.is_host or self._can("moderate") or self._can("ops")):
                menu.add_separator()
            if self.is_host and not u["host"]:
                menu.add_command(label="Permissions...", command=lambda: self.open_control(u["uid"]))
            if self._can("ops") and not u["host"]:
                add("Remove operator" if u["op"] else "Make operator", f"/{'un' if u['op'] else ''}op {name}")
            if self._can("moderate") and not u["host"]:
                menu.add_command(label="Warn...", command=lambda: self._ask_warning(name))
                if self._warned(u):
                    add("Remove a warning", f"/unwarn {name}")
                    add("Remove all warnings", f"/unwarn {name} all")
                no_board = u.get("own", {}).get("board") is False
                add("Allow on the whiteboard" if no_board else "Ban from the whiteboard", f"/whiteboard {'un' if no_board else ''}ban {name}")
                add("Unmute" if u["muted"] else "Mute", f"/{'un' if u['muted'] else ''}mute {name}")
                add("Kick", f"/kick {name}")
                menu.add_command(label="Ban", command=lambda: messagebox.askyesno(
                    "Ban user", f"Ban {name} from this room?", parent=self.root) and self._send(f"/ban {name}"))
        menu.tk_popup(event.x_root, event.y_root)
        return "break"

    def _build_main_menu(self):
        """The menu, in groups. Things the host doesn't allow are left out, because Windows draws greyed out lines badly on a dark menu."""
        menu = self._menu()
        rooms = [(f"{'● ' if g is self.live else ''}{self._live_name(g)}   ({g['name']}, {len(g['people'])} here)",
                  lambda i=g["id"]: self.join_live(i), None) for g in self.lives.values() if g["kind"] == "room"]
        lives = [("Create Live...", self.new_live, "live"), None] + (rooms or [("No lives right now", lambda: None, None)])
        speak = [("Open the call", self.open_live, None)] if self._live_me() and self.live["kind"] != "room" else []
        groups = (
            [("Pop out the chat", self.open_pop, None)],
            [("Send", [("Files...", self.share_files, "files"), ("A folder...", self.share_folder, "files"), None,
                       ("A picture...", self.send_picture_file, "pictures"), ("A picture from the camera...", self.open_camera, "pictures"),
                       ("A screenshot...", self.take_screenshot, "pictures"), None,
                       ("A voice message", self.start_voice, "voice"), ("A poll...", self.open_poll, "polls")], None),
             ("Play", [(title, lambda g=game: self._send(f"/game {g}"), "games") for game, (title, _) in TABLE_GAMES.items()]
              + [None, ("Draw and guess", lambda: self._send("/sketch"), "games")], None),
             ("Together", [("Whiteboard", self.open_board, None),
                           ("Turn the whiteboard on" if self._board_off() else "Turn the whiteboard off",
                            lambda off=self._board_off(): self._send("/whiteboard " + ("on" if off else "off")), "moderate"), ("Group chats", self.open_groups, None),
                           ("Shared to-do list", self.open_todo, None), ("Start a timer", lambda: self._prefill("/timer 5m "), "timer")], None),
             ("Lives", lives, None), *speak],
            [("This chat", [("Find in chat   Ctrl+F", self.open_search, None), ("Save chat to file...", self.save_chat, None),
                            ("Clear my screen", lambda: self._send("/clear"), None)], None),
             ("Files...", lambda: self.open_files("available"), None)],
            [("Settings and extras", [("Settings...", self.open_settings, None), ("Server Settings...", self.open_control, None),
                                      *([("Host Console...", self.open_console, None)] if self.is_host else []), ("Choose microphone...", self.open_microphones, None),
                                      ("Make your own theme...", self.open_theme_maker, None), ("Add-ons...", self.open_addons, None), None,
                                      ("All commands", lambda: self._send("/help"), None)], None)])

        def fill(into, items):
            line = False
            for item in items:
                if item is None:
                    line = into.index("end") is not None
                    continue
                label, what, right = item
                if right and not self._can(right):
                    continue
                part = None
                if isinstance(what, list):
                    part = self._menu(into)
                    fill(part, what)
                    if part.index("end") is None:       # nothing in it is allowed
                        continue
                if line:
                    into.add_separator()
                    line = False
                if part:
                    into.add_cascade(label=label, menu=part)
                else:
                    into.add_command(label=label, command=what)
        fill(menu, [item for group in groups for item in [None] + group])
        return menu

    def _open_main_menu(self):
        self.msg_entry = self.main_entry
        self._build_main_menu().tk_popup(self.menu_btn.winfo_rootx(), self.menu_btn.winfo_rooty() + self.menu_btn.winfo_height())

    def _copy(self, text):
        self.root.clipboard_clear()
        self.root.clipboard_append(text)

    def _show_users(self):
        self.user_list.delete(0, "end")
        for i, u in enumerate(self.users):
            label = " " + ("★ " if u["host"] or u["op"] else "") + u["name"]
            notes = [n for n, on in (("host", u["host"]), ("operator", u["op"] and not u["host"]), ("you", u["uid"] == self.my_uid), ("AFK", u["afk"]),
                                     ("muted", u["muted"]), ("ignored", u["uid"] in self.ignored), ("verified", u["ver"])) if on]
            if self._warned(u):
                notes.append(self._warned(u))
            if notes:
                label += f" ({', '.join(notes)})"
            if u["status"]:
                label += f" - {u['status']}"
            self.user_list.insert("end", label)
            self.user_list.itemconfig(i, foreground=self.theme["muted"] if u["afk"] else
                                      (NAME_COLOURS[u["col"]][_is_dark(self.theme["panel"])] if u.get("col") in NAME_COLOURS else
                                       self.theme["op"] if u["op"] else self.theme["fg"]))
        self.online_var.set(f"Online ({len(self.users)})")
        if self.is_host:
            self.control_btn.pack(fill="x", pady=(6, 0))
        else:
            self.control_btn.pack_forget()
        if self._can("pin"):
            self.unpin_btn.pack(side="right", padx=(6, 0))
        else:
            self.unpin_btn.pack_forget()
        self._show_control()

    # ------------------------------------------------------------------
    #  Notifications
    # ------------------------------------------------------------------
    def _is_focused(self):
        try:
            return self.root.focus_displayof() is not None
        except (KeyError, tk.TclError):
            return True

    def _on_focus(self, event=None):
        if event is not None and event.widget is not self.root:
            return
        if self.hidden_by_eject and (time.time() - self.ejected_at < 1.5 or self.root.state() != "normal"):
            return      # closing pop-ups during an eject can briefly focus the window
        self.hidden_by_eject = False
        waiting, self.warnings_waiting = self.warnings_waiting, []
        for d in waiting:
            self._show_warning(d)
        self._seen_messages()

    def _seen_messages(self):
        self.unread = 0
        self.root.title(f"LAN-Link {VERSION}")

    def _notify(self, title, text, important=False):
        if self.hidden_by_eject:
            return
        focused = self._is_focused()
        if not focused:
            self.unread += 1
            self.root.title(f"({self.unread}) LAN-Link {VERSION}")
        if self.settings["sound"] and (important or not focused):
            try:
                self.root.bell()
            except tk.TclError:
                pass
        if not focused and (important or self.settings["popups_all"]):
            if self.settings["popups"]:
                self._show_toast(title, text)
            self._flash_taskbar()

    def _flash_taskbar(self):
        if os.name != "nt":
            return
        try:
            hwnd = ctypes.windll.user32.GetParent(ctypes.c_void_p(self.root.winfo_id()))
            ctypes.windll.user32.FlashWindow(ctypes.c_void_p(hwnd), True)
        except Exception:
            pass

    def _show_toast(self, title, text):
        if self.toast is not None and self.toast.winfo_exists():
            self.toast.destroy()
        t = self.theme
        win = self.toast = tk.Toplevel(self.root)
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        win.configure(bg=t["accent"])
        inner = tk.Frame(win, bg=t["panel"], padx=14, pady=10)
        inner.pack(fill="both", expand=True, padx=2, pady=2)
        tk.Label(inner, text=title[:40], bg=t["panel"], fg=t["fg"], font=("", 10, "bold")).pack(anchor="w")
        tk.Label(inner, text=text[:140], bg=t["panel"], fg=t["fg"], wraplength=260, justify="left").pack(anchor="w")
        win.update_idletasks()
        w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        win.geometry(f"+{win.winfo_screenwidth() - w - 20}+{win.winfo_screenheight() - h - 70}")

        def clicked(event):
            win.destroy()
            self.root.deiconify()
            self.root.lift()
            self.root.focus_force()
        for widget in (win, inner) + tuple(inner.winfo_children()):
            widget.bind("<Button-1>", clicked)
        win.after(5000, win.destroy)

    # ------------------------------------------------------------------
    #  The small chat window
    # ------------------------------------------------------------------
    def _popped_out(self):
        return bool(self.pop and self.pop.winfo_exists())

    def open_pop(self):
        """Pop out: only the room chat and the message box, to keep on top of other windows."""
        if not self.connected or self.hidden_by_eject:
            return
        if self._popped_out():
            self.pop.deiconify()
            self.pop.lift()
            self.pop.ui["entry"].focus_set()
            return
        win = self.pop = self._popup(f"{self.room_name} - LAN-Link", "380x460")
        win.minsize(280, 220)
        width, height = win.winfo_screenwidth(), win.winfo_screenheight()
        win.geometry(f"380x460+{max(0, width - 420)}+{max(0, height - 660)}")       # at the bottom right, out of the way
        top = ttk.Frame(win, padding=(8, 6))
        top.pack(fill="x")
        ttk.Button(top, text="Pop in", style="SmallAccent.TButton", command=self.pop_in).pack(side="right")
        stay = tk.BooleanVar(win, self.settings["pop_top"])

        def keep_on_top():
            self.settings["pop_top"] = stay.get()
            self.settings.save()
            win.attributes("-topmost", stay.get())
        ttk.Checkbutton(top, text="Stay on top", variable=stay, command=keep_on_top).pack(side="left")
        win.attributes("-topmost", stay.get())

        bottom = ttk.Frame(win, padding=(8, 4, 8, 8))
        bottom.pack(side="bottom", fill="x")
        compose = ttk.Frame(bottom)
        ttk.Button(compose, text="✕", width=3, style="Small.TButton", command=self._cancel_compose).pack(side="right")
        ttk.Label(compose, textvariable=self.compose_var, style="Link.TLabel").pack(side="left")
        voice = ttk.Frame(bottom)
        ttk.Button(voice, text="✕", width=3, style="Small.TButton", command=self.cancel_voice).pack(side="right")
        ttk.Button(voice, text="Send", style="Small.TButton", command=self.send_voice).pack(side="right", padx=4)
        ttk.Label(voice, textvariable=self.voice_var, style="Error.TLabel").pack(side="left")
        row = ttk.Frame(bottom)
        row.pack(side="bottom", fill="x")
        # Both text boxes show the same text as the ones in the main window
        entry = TextPeer(self.main_entry, row, height=1, width=10, wrap="word", undo=True, padx=8, pady=6, relief="flat", highlightthickness=1)

        def here(command):
            self.msg_entry = entry
            command()
        icons = {"smile": ttk.Button(row, image=self.icons["smile"], command=lambda: here(self.open_emoji)),
                 "mic": ttk.Button(row, image=self.icons["mic"], command=lambda: here(self.voice_button))}
        for b in icons.values():
            b.pack(side="left", padx=(0, 4))
        icons["mic"].bind("<Button-3>", lambda e: self.open_microphones())
        ttk.Button(row, text="Send", style="Accent.TButton", width=6, command=lambda: here(self.send_message)).pack(side="right", padx=(6, 0))
        entry.pack(side="left", fill="x", expand=True)
        self._bind_entry(entry)

        wrap = ttk.Frame(win, padding=(8, 0))
        wrap.pack(fill="both", expand=True)
        scroll = ttk.Scrollbar(wrap)
        scroll.pack(side="right", fill="y")
        box = TextPeer(self.chat_box, wrap, state="disabled", wrap="word", width=10, height=5, relief="flat", padx=8, pady=6,
                       highlightthickness=0, cursor="arrow", spacing1=2, spacing3=2)
        box.pack(side="left", fill="both", expand=True)
        scroll.configure(command=box.yview)
        box.configure(yscrollcommand=scroll.set)
        box.bind("<Configure>", lambda e: win.ui["last"] and win.after_idle(self._pop_follow, True))
        box.bind("<ButtonRelease-1>", self._on_chat_click)
        for ev in ("<Button-3>", "<Button-2>", "<Control-Button-1>"):
            box.bind(ev, self._message_menu)
        win.ui = {"entry": entry, "box": box, "icons": icons, "compose": compose, "voice": voice, "row": row, "last": True}
        win.protocol("WM_DELETE_WINDOW", self.pop_in)
        win.bind("<Destroy>", lambda e: e.widget is win and self._pop_gone())
        win.bind("<FocusIn>", lambda e: self._seen_messages())
        self._theme_pop()
        self._show_bars()
        self.root.after_idle(self._pop_follow, True)
        entry.focus_set()

    def pop_in(self):
        """Back to the main window, with whatever was being written."""
        if self._popped_out():
            self.pop.destroy()
        self.root.deiconify()
        self.root.lift()
        self.msg_entry.focus_set()

    def _pop_gone(self):
        self.pop = None
        self.msg_entry = self.main_entry

    def _pop_at_end(self):
        return self._popped_out() and self.pop.ui["box"].yview()[1] > 0.99

    def _pop_follow(self, at_end):
        """Keep showing the newest message, unless somebody scrolled up to read."""
        if at_end and self._popped_out():
            self.pop.ui["box"].see("end")

    def _theme_pop(self):
        if not self._popped_out():
            return
        for new, old in ((self.pop.ui["box"], self.chat_box), (self.pop.ui["entry"], self.main_entry)):
            for option in ("bg", "fg", "font", "insertbackground", "selectbackground", "selectforeground", "inactiveselectbackground",
                           "highlightbackground", "highlightcolor"):
                new.configure(**{option: old.cget(option)})
        for name, b in self.pop.ui["icons"].items():
            b.configure(image=self.icons[name])

    def _show_bars(self):
        """The 'Replying to' and recording lines, in the small window as well."""
        if not self._popped_out():
            return
        ui = self.pop.ui
        for bar, on in ((ui["compose"], self.compose_mode), (ui["voice"], self.recorder and not self.voice_gc)):
            bar.pack_forget()
            if on:
                bar.pack(fill="x", pady=(0, 4))

    # ------------------------------------------------------------------
    #  Writing messages
    # ------------------------------------------------------------------
    def _bind_entry(self, entry):
        """The keys of a message box. The one that is used last is self.msg_entry."""
        entry.bind("<FocusIn>", lambda e: setattr(self, "msg_entry", entry))
        entry.bind("<Return>", self._on_return)
        entry.bind("<Up>", lambda e: self._recall_sent(-1))
        entry.bind("<Down>", lambda e: self._recall_sent(1))
        entry.bind("<Tab>", self._on_tab)
        entry.bind("<Escape>", lambda e: self._cancel_compose())
        entry.bind("<KeyRelease>", self._on_typed)
        entry.bind("<<Paste>>", self._on_paste)

    def _entry_text(self):
        return self.msg_entry.get("1.0", "end-1c")

    def _set_entry(self, text):
        self.msg_entry.delete("1.0", "end")
        self.msg_entry.insert("1.0", text)
        self._resize_entry()

    def _prefill(self, text):
        self._set_entry(text)
        self.msg_entry.focus_set()

    def _resize_entry(self):
        for entry in [self.main_entry] + ([self.pop.ui["entry"]] if self._popped_out() else []):
            lines = entry.count("1.0", "end", "displaylines")
            n = (lines[0] if isinstance(lines, tuple) else lines) or 1
            entry.configure(height=min(6 if entry is self.main_entry else 4, max(1, n)))

    def _on_return(self, event):
        if event.state & 0x1:       # Shift+Enter starts a new line
            self.root.after_idle(self._resize_entry)
            return None
        self.send_message()
        return "break"

    def _on_typed(self, event):
        self._resize_entry()
        if event.keysym != "Tab":
            self.complete_state = None
        text = self._entry_text()
        if (self.settings["send_typing"] and event.char and text.strip() and not text.startswith("/")
                and time.time() - self.last_typing_sent > 3):
            self.last_typing_sent = time.time()
            self._send("TYPING")

    def _recall_sent(self, step):
        """Up and Down walk through what you sent before (unless you are writing several lines)."""
        if "\n" in self._entry_text() or not self.sent_history:
            return None
        self.sent_pos = min(len(self.sent_history), max(0, self.sent_pos + step))
        self._set_entry(self.sent_history[self.sent_pos] if self.sent_pos < len(self.sent_history) else "")
        return "break"

    def _on_tab(self, event):
        """Complete /commands and usernames. Press Tab again for the next match."""
        before = self.msg_entry.get("1.0", "insert")
        if self.complete_state and self.complete_state["now"] == before:
            st = self.complete_state
            st["i"] = (st["i"] + 1) % len(st["options"])
        else:
            word = re.search(r"\S*$", before).group(0)
            if not word:
                return "break"
            names = [u["name"] for u in self.users if u["uid"] != self.my_uid]
            if word.startswith("/") and word == before:
                options = [c + " " for c in ALL_COMMANDS if c.startswith(word.lower())]
            elif word.startswith("@"):
                options = [f"@{n} " for n in names if n.lower().startswith(word[1:].lower())]
            else:
                options = [n + " " for n in names if n.lower().startswith(word.lower())]
            if not options:
                return "break"
            st = self.complete_state = {"options": options, "i": 0, "base": before[:len(before) - len(word)]}
        new = st["base"] + st["options"][st["i"]]
        self.msg_entry.delete("1.0", "insert")
        self.msg_entry.insert("1.0", new)
        st["now"] = new
        return "break"

    def _set_compose(self, mode, mid):
        m = self.messages.get(mid)
        if not m:
            return
        self.compose_mode = (mode, mid)
        if mode == "edit":
            self._set_entry(m["text"])
            self.compose_var.set("Editing your message")
        else:
            label = m["text"] or message_label(m)
            self.compose_var.set(f"Replying to {m['user']}: {' '.join(label.split())[:60]}")
        self.compose_bar.pack(fill="x", before=self.entry_frame, pady=(0, 4))
        self._show_bars()
        self.msg_entry.focus_set()

    def _cancel_compose(self):
        if self.compose_mode:
            if self.compose_mode[0] == "edit":
                self._set_entry("")
            self.compose_mode = None
            self.compose_bar.pack_forget()
            self._show_bars()

    def _send(self, line):
        """Send one line to the room."""
        if not self.connected or not self.sock:
            return False
        try:
            with self.send_lock:           # the microphone sends from its own thread
                self.sock.sendall((line + "\n").encode("utf-8"))
            return True
        except OSError:
            self.event_queue.put(("lost", self.sock))
            return False

    # ------------------------------------------------------------------
    #  Private chat windows
    # ------------------------------------------------------------------
    def open_dm(self, name):
        key = name.lower()
        ui = self.dm_windows.get(key)
        if ui and ui["win"].winfo_exists():
            ui["win"].lift()
            ui["entry"].focus_set()
            return
        win = self._popup(f"Private chat with {name}", "420x420")
        t = self.theme
        calls = ttk.Frame(win, padding=(8, 8, 8, 0))
        calls.pack(fill="x")
        ttk.Button(calls, text="📞 Call", style="Small.TButton", command=lambda: self.call(name)).pack(side="right")
        row = ttk.Frame(win, padding=8)
        row.pack(side="bottom", fill="x")
        entry = ttk.Entry(row)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 6))
        box = tk.Text(win, state="disabled", wrap="word", relief="flat", padx=10, pady=8, bg=t["chat_bg"], fg=t["chat_fg"],
                      font=self.chat_font, highlightthickness=0, spacing3=3)
        box.pack(fill="both", expand=True)
        box.tag_configure("me", foreground=t["info"], font=self.chat_font + ("bold",))
        box.tag_configure("them", foreground=t["private"], font=self.chat_font + ("bold",))
        box.tag_configure("muted", foreground=t["muted"])
        self.dm_windows[key] = {"win": win, "box": box, "entry": entry, "name": name}

        def send(event=None):
            text = entry.get().strip()
            if text and self._send(f"/msg {name} {text[:MAX_MESSAGE_LEN]}"):
                entry.delete(0, "end")
        entry.bind("<Return>", send)
        ttk.Button(row, text="Send", style="Accent.TButton", command=send).pack(side="right")
        self._refresh_dm(key)
        entry.focus_set()

    def _refresh_dm(self, key):
        ui = self.dm_windows.get(key)
        if not ui or not ui["win"].winfo_exists():
            return
        box = ui["box"]
        box.configure(state="normal")
        box.delete("1.0", "end")
        for mine, when, text in self.dms.get(key, []):
            if mine is None:              # about a call
                box.insert("end", f"[{when}] {text}\n", "muted")
                continue
            box.insert("end", f"[{when}] ", "muted", "You: " if mine else f"{ui['name']}: ", "me" if mine else "them", text + "\n")
        box.configure(state="disabled")
        box.see("end")

    def _record_dm(self, line):
        """Keep private messages per person. Returns False if the sender is ignored."""
        m = re.match(r"\[(\d\d:\d\d:\d\d)\] \[PRIVATE (?:-> HOST )?(from|to) ([^\]]+)\] (.*)", line)
        if m:
            when, way, name, text = m.groups()
            if way == "from" and self._is_ignored_name(name):
                return False
            if name == "Host":
                name = next((u["name"] for u in self.users if u["host"]), name)
            log = self.dms.setdefault(name.lower(), [])
            log.append((way == "to", when, text))
            del log[:-300]
            self._refresh_dm(name.lower())
        return True

    # ------------------------------------------------------------------
    #  Ignoring people, nudges, scheduled messages
    # ------------------------------------------------------------------
    def _is_ignored_name(self, name):
        return any(u["uid"] in self.ignored for u in self.users if u["name"].lower() == name.lower())

    def _set_ignored(self, name, on):
        u = next((u for u in self.users if u["name"].lower() == name.lstrip("@").lower()), None)
        if not u or u["uid"] == self.my_uid:
            self._note(f"Usage: /{'ignore' if on else 'unignore'} <another user who is online>")
        elif on:
            self.ignored.add(u["uid"])
            self._note(f"You will no longer see messages from {u['name']}. Undo it with /unignore {u['name']}")
        else:
            self.ignored.discard(u["uid"])
            self._note(f"You will see new messages from {u['name']} again")
        self._show_users()

    def _on_nudge(self, name):
        if self._is_ignored_name(name) or not self.settings["nudges"]:
            return
        self._note(f"👋 {name} nudged you")
        self._notify(name, "nudged you 👋", important=True)
        if self.hidden_by_eject or self.root.state() != "normal":
            return
        x, y = self.root.winfo_x(), self.root.winfo_y()

        def shake(n):
            if n == 0 or self.hidden_by_eject:
                self.root.geometry(f"+{x}+{y}")
                return
            self.root.geometry(f"+{x + (8 if n % 2 else -8)}+{y}")
            self.root.after(35, shake, n - 1)
        shake(12)

    def _schedule(self, arg):
        m = re.fullmatch(r"(\d{1,5})\s*([smh]?)\s+(.+)", arg)
        if not m or m.group(3).startswith("/") or not 0 < int(m.group(1)) * SECONDS_IN[m.group(2)] <= 86400:
            self._note("Usage: /schedule 10m Good luck everyone!   (s, m or h, up to 24h)")
            return
        text, session = m.group(3)[:MAX_MESSAGE_LEN], self.session_no

        def go():
            if session == self.session_no and not self._send("SAY:" + json.dumps({"text": text})):
                self._note(f"Your scheduled message was not sent because you were offline: {text}")
        self.root.after(int(m.group(1)) * SECONDS_IN[m.group(2)] * 1000, go)
        self._note(f"This will be sent in {m.group(1)}{m.group(2) or 'm'}: {text}")

    # ------------------------------------------------------------------
    #  Screenshots and pasted pictures
    # ------------------------------------------------------------------
    def _on_paste(self, event=None, gc=None):
        """Ctrl+V: a copied picture is offered for sharing, text is pasted as usual."""
        self.root.after_idle(self._resize_entry)
        try:
            if self.root.clipboard_get():
                return None
        except tk.TclError:
            pass          # there is no text on the clipboard
        try:
            from PIL import Image, ImageGrab
            img = ImageGrab.grabclipboard()
        except Exception:
            return None
        if isinstance(img, Image.Image):
            self._confirm_picture(img, gc)
            return "break"
        return None

    def take_screenshot(self, gc=None):
        if not self.connected:
            return
        try:
            from PIL import ImageGrab
        except ImportError:
            if messagebox.askyesno("Screenshots need an add-on", "Taking screenshots needs a free add-on. Install it now?", parent=self.root):
                self.open_addons("pillow")
            return
        self.root.withdraw()      # so LAN-Link itself is not in the picture

        def grab():
            img = error = None
            try:
                img = ImageGrab.grab()
            except Exception as e:
                error = e
            if not self.hidden_by_eject:
                self.root.deiconify()
            if img is not None:
                self._confirm_picture(img, gc)
            else:
                self._note(f"The screenshot did not work: {error}")
        self.root.after(500, grab)

    def _confirm_picture(self, img, gc=None):
        """Show the picture first. Nothing is shared until the user presses Share."""
        if not self.connected or self.hidden_by_eject:
            return
        img = img.convert("RGB")
        small = img.copy()
        small.thumbnail((560, 360))
        out = io.BytesIO()
        small.save(out, "PNG")
        win = self._popup("Share this picture?")
        win.resizable(False, False)
        win.preview = tk.PhotoImage(master=win, data=base64.b64encode(out.getvalue()))
        tk.Label(win, image=win.preview, bg=self.theme["bg"]).pack(padx=12, pady=12)
        ttk.Label(win, text=f"It goes to {self._group_name(gc)}.", style="Muted.TLabel").pack()
        row = ttk.Frame(win, padding=12)
        row.pack(anchor="e")

        def share():
            win.destroy()

            def make():
                whole = io.BytesIO()
                img.save(whole, "PNG")
                return make_photo(whole.getvalue())
            threading.Thread(target=self._send_photo_bg, args=(make, "", self.session_no, gc), daemon=True).start()
        ttk.Button(row, text="Cancel", command=win.destroy).pack(side="left", padx=6)
        ttk.Button(row, text="Share", style="Accent.TButton", command=share).pack(side="left")
        win.share = share

    # ------------------------------------------------------------------
    #  Shared to-do list
    # ------------------------------------------------------------------
    def open_todo(self):
        if self.todo_win and self.todo_win.winfo_exists():
            self.todo_win.lift()
            return
        if not self.connected:
            return
        win = self.todo_win = self._popup("Shared to-do list", "440x460")
        row = ttk.Frame(win, padding=10)
        row.pack(side="bottom", fill="x")
        entry = ttk.Entry(row)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 6))

        def add(event=None):
            text = entry.get().strip()
            if text and self._send("/todo add " + text):
                entry.delete(0, "end")
        entry.bind("<Return>", add)
        ttk.Button(row, text="Add", style="Accent.TButton", command=add).pack(side="right")
        t = self.theme
        self.todo_box = tk.Text(win, state="disabled", wrap="word", relief="flat", padx=12, pady=10, bg=t["chat_bg"], cursor="arrow",
                                fg=t["chat_fg"], font=self.chat_font, highlightthickness=0, spacing1=3, spacing3=3)
        self.todo_box.pack(fill="both", expand=True)
        self.todo_box.tag_configure("done", foreground=t["muted"], overstrike=True)
        self.todo_box.tag_configure("muted", foreground=t["muted"])
        self._show_todos()
        entry.focus_set()

    def _show_todos(self):
        if not self.todo_win or not self.todo_win.winfo_exists():
            return
        box = self.todo_box
        box.configure(state="normal")
        box.delete("1.0", "end")
        if not self.todos:
            box.insert("end", "Nothing to do yet. Add something below.", "muted")
        for item in self.todos:
            i = int(item["id"])
            for tag, command in ((f"tick{i}", "done"), (f"del{i}", "remove")):
                box.tag_bind(tag, "<Button-1>", lambda e, c=command, i=i: self._send(f"/todo {c} {i}"))
            box.insert("end", "☑ " if item["done"] else "☐ ", f"tick{i}", item["text"], (f"tick{i}",) + (("done",) if item["done"] else ()),
                       f"   {item['by']}, #{i}   ", "muted", "✕", (f"del{i}", "muted"), "\n")
        box.configure(state="disabled")

    # ------------------------------------------------------------------
    #  Room timer and draw and guess
    # ------------------------------------------------------------------
    def _show_clock(self, ui):
        """The time left for this move, in the window of a game."""
        s = ui["state"]
        left = int(s["ends"] - time.time() + 0.5) if s.get("ends") else None
        if left is None or s.get("over") or s.get("state") == "over":
            text = ""
        else:
            left = min(MOVE_SECONDS, max(0, left))
            text = f"⏱ {left // 60}:{left % 60:02d}" + (" left, or you lose" if s["my_turn"] else "")
        ui["clock"].configure(text=text, style="Error.TLabel" if text and s["my_turn"] and left <= 15 else "TLabel")

    def _show_countdowns(self):
        """The bar with the room timer, and the line above the whiteboard."""
        if self.timer:
            left = max(0, int(self.timer["ends"] - time.time() + 0.5))
            self.timer_var.set(f"⏳ {self.timer['label']}   {left // 3600}:{left % 3600 // 60:02d}:{left % 60:02d}")
        for ui in self.tables.values():
            if ui["state"].get("game") == "blackjack" and ui["state"].get("ends") and ui["win"].winfo_exists():
                self._draw_blackjack(ui)
            elif "clock" in ui and ui["win"].winfo_exists():
                self._show_clock(ui)
        for ui in self.games.values():
            if ui["win"].winfo_exists():
                self._show_clock(ui)
        g = self.sketch
        if self.board and self.board.winfo_exists():
            if not g or self.board_mode == "me":
                text = self._board_hint()
            elif g["phase"] == "break":
                text = "Next round in a moment..."
            else:
                left = max(0, int(g["ends"] - time.time() + 0.5))
                text = (f"Draw: {g['word']}" if g["you_draw"] else f"{g['artist']} is drawing: {g['hint']}   (guess in the chat)") + f"   {left}s"
            self.board_label.configure(text=text)

    def _on_sketch(self, g):
        if g:
            g["ends"] = time.time() + g["left"]
        self.sketch = g
        if g and g["phase"] == "draw":
            text = (f"🎨 Your turn! Draw: {g['word']}  " if g["you_draw"] else
                    f"🎨 Round {g['round']} of {g['rounds']}: {g['artist']} is drawing. Guess in the chat!  ")
            self._add_entry({"line": "SYS_ALERT:" + text.strip()}, [
                (text, ("alert",)), ("[Open whiteboard]", ("url", "link", "act|board|")), ("\n", ())])
            if g["you_draw"]:
                self._notify("Draw and guess", "It's your turn to draw!", important=True)
        self._show_countdowns()

    # ------------------------------------------------------------------
    #  Theme maker
    # ------------------------------------------------------------------
    CUSTOM_PARTS = (("bg", "Window"), ("panel", "Buttons and member list"), ("field", "Text boxes"), ("fg", "Text"),
                    ("accent", "Main colour"), ("chat_bg", "Chat background"), ("chat_fg", "Chat text"))

    def use_custom_theme(self):
        if 9 in THEMES:
            self.set_theme(9)
        else:
            self.open_theme_maker()

    def open_theme_maker(self):
        if self.maker_win and self.maker_win.winfo_exists():
            self.maker_win.lift()
            return
        win = self.maker_win = self._popup("Make your own theme")
        win.resizable(False, False)
        box = ttk.Frame(win, padding=16)
        box.pack()
        before, saved = self.ui_mode, THEMES.get(9)
        start = saved or self.theme
        colours = {k: start[k] for k, _ in self.CUSTOM_PARTS}
        swatches = {}

        def preview():
            THEMES[9] = custom_theme(colours)
            self.ui_mode = 9
            self._apply_ui_theme()
            for k, b in swatches.items():
                b.configure(bg=colours[k], activebackground=colours[k])

        def pick(k, label):
            c = colorchooser.askcolor(colours[k], parent=win, title=label)[1]
            if c:
                colours[k] = c
                preview()
        for i, (k, label) in enumerate(self.CUSTOM_PARTS):
            ttk.Label(box, text=label).grid(row=i, column=0, sticky="w", pady=4, padx=(0, 20))
            swatches[k] = tk.Button(box, width=8, relief="flat", bg=colours[k], activebackground=colours[k],
                                    command=lambda k=k, label=label: pick(k, label))
            swatches[k].grid(row=i, column=1, pady=4)

        def surprise():
            colours.update(random_colours())
            preview()

        def cancel():
            if saved:
                THEMES[9] = saved
            else:
                THEMES.pop(9, None)
            self.ui_mode = before
            self._apply_ui_theme()
            win.destroy()

        def save():
            THEMES[9] = custom_theme(colours)
            self.settings["custom_theme"] = dict(colours)
            win.destroy()
            self.set_theme(9)
        row = ttk.Frame(box)
        row.grid(row=len(colours), column=0, columnspan=2, pady=(12, 0))
        ttk.Button(row, text="Surprise me", command=surprise).pack(side="left")
        ttk.Button(row, text="Cancel", command=cancel).pack(side="left", padx=6)
        ttk.Button(row, text="Save", style="Accent.TButton", command=save).pack(side="left")
        win.protocol("WM_DELETE_WINDOW", cancel)
        win.cancel, win.surprise, win.save = cancel, surprise, save

    # ------------------------------------------------------------------
    #  Voice messages
    # ------------------------------------------------------------------
    def voice_button(self, gc=None):
        if self.recorder:
            self.send_voice()
        else:
            self.voice_gc = gc
            self.start_voice(True)

    def _find_microphone(self):
        """The device to use: the chosen microphone, or None for the system's default."""
        name = self.settings["microphone"]
        if not name or name == DEFAULT_MIC:
            return None
        for found, device in list_microphones():
            if found == name:
                return device
        raise LookupError(name)

    def start_voice(self, chosen=False):
        if not self.connected or self.recorder or self.hidden_by_eject:
            return
        if not chosen:
            self.voice_gc = None         # from the menu it is for the whole room
        if not self.settings["microphone"]:
            self.open_microphones(then_record=True)      # the first time, ask which microphone to use
            return
        Player.stop()
        try:
            self.recorder = Recorder(self._find_microphone())
        except LookupError as e:
            self._note(f"Your microphone '{e.args[0]}' is not connected. Pick another one")
            self.open_microphones(then_record=True)
            return
        except OSError as e:
            self._note(f"Could not record: {e}")
            if sys.platform.startswith("linux") and not linux_sound_ready():
                self.open_addons()
            else:
                self.open_microphones(then_record=True)
            return
        self.voice_started = time.time()
        self._show_voice_bar()
        self._voice_tick(self.recorder)

    def _voice_tick(self, rec):
        if rec is not self.recorder:
            return
        secs = time.time() - self.voice_started
        if rec.error:
            self.cancel_voice()
            self._note(f"Recording stopped: {rec.error}")
            return
        if secs >= VOICE_SECONDS:
            rec.stopping.set()
            self.voice_var.set("■ That's one minute, the longest a voice message can be. Send it or throw it away.")
            return
        bars = min(10, round(10 * (rec.level / 20000) ** 0.5))
        self.voice_var.set(f"● 0:{int(secs):02d}  {'█' * bars}{'░' * (10 - bars)}" +
                           ("   No sound yet. Wrong microphone?" if secs > 2 and rec.level <= SILENCE else ""))
        self.root.after(120, self._voice_tick, rec)

    def cancel_voice(self):
        rec, self.recorder = self.recorder, None
        self._hide_voice_bar()
        if rec:
            rec.cancel()

    def send_voice(self):
        rec, self.recorder = self.recorder, None
        self._hide_voice_bar()
        if rec:
            threading.Thread(target=self._encode_voice_bg, args=(rec, self.session_no, self.voice_gc), daemon=True).start()

    def _encode_voice_bg(self, rec, session, gc=None):
        line = error = ""
        try:
            samples = rec.stop()
            if len(samples) < VOICE_RATE // 3:
                error = "That recording was too short. Press the microphone, speak, then press Send voice message"
            elif max(max(samples), -min(samples)) <= SILENCE:
                error = "Only silence was recorded, so nothing was sent. Pick another microphone with Menu > Settings and extras > Choose microphone"
            else:
                line = "VOICE:" + json.dumps({"data": base64.b64encode(adpcm_encode(samples)).decode("ascii"),
                                              "bars": loudness_bars(samples), "gc": gc})
        except Exception as e:
            error = f"The recording could not be used: {e!r}"
        self.event_queue.put(("voice_out", (session, line, error)))

    def open_microphones(self, then_record=False, then=None):
        """Pick a microphone. The bar moves while you speak, and Test plays back what it heard."""
        if self.mic_win and self.mic_win.winfo_exists():
            self.mic_win.lift()
            return
        self.cancel_voice()
        win = self.mic_win = self._popup("Choose your microphone")
        win.resizable(False, False)
        win.attributes("-topmost", self._popped_out() and self.settings["pop_top"])
        t = self.theme
        box = ttk.Frame(win, padding=16)
        box.pack()
        ttk.Label(box, text="Which microphone should LAN-Link use?", font=("", 12, "bold")).pack(anchor="w")
        ttk.Label(box, text="Click one and speak. The right one makes the bar move.", style="Muted.TLabel").pack(anchor="w", pady=(2, 8))
        lst = tk.Listbox(box, width=52, height=7, activestyle="none", exportselection=False, relief="flat", highlightthickness=0,
                         bg=t["field"], fg=t["fg"], selectbackground=t["accent"], selectforeground=t["accent_fg"])
        lst.pack(fill="x")
        bar = ttk.Progressbar(box, maximum=100)
        bar.pack(fill="x", pady=(10, 4))
        info = ttk.Label(box, wraplength=430, justify="left")
        info.pack(anchor="w")
        ui = win.ui = {"mics": [], "rec": None, "heard": False, "testing": None, "list": lst, "info": info, "bar": bar}

        def stop():
            if ui["rec"]:
                ui["rec"].cancel()
            ui["rec"] = ui["testing"] = None

        def listen(event=None):
            stop()
            ui["heard"], ui["since"], bar["value"] = False, time.time(), 0
            pick = lst.curselection()
            if not pick:
                return
            try:
                ui["rec"] = Recorder(ui["mics"][pick[0]][1])
                info.configure(text="Listening... say something.")
            except OSError as e:
                info.configure(text=f"This one can't be used: {e}")

        def refresh():
            ui["mics"] = [(DEFAULT_MIC, None)] + list_microphones()
            lst.delete(0, "end")
            for name, _ in ui["mics"]:
                lst.insert("end", "  " + name)
            names = [m[0] for m in ui["mics"]]
            now = self.settings["microphone"]
            i = names.index(now) if now in names else 0
            lst.selection_set(i)
            lst.see(i)
            listen()
            if len(names) == 1:
                info.configure(text="No microphone was found. Plug one in and press Refresh.")

        def test():
            Player.stop()
            listen()
            if ui["rec"]:
                ui["testing"] = time.time() + 3

        def play_test(rec):
            try:
                samples = rec.stop()
                folder = tempfile.mkdtemp(prefix="lan-link-")
                self.temp_files.append(folder)
                path = os.path.join(folder, "test.wav")
                write_wav(path, samples)
                self.event_queue.put(("mic_test", path))
            except (OSError, ValueError) as e:
                self.event_queue.put(("chat", f"SYS_ALERT:** The test did not work: {e} **"))

        def tick():
            if not win.winfo_exists():
                stop()
                return
            rec = ui["rec"]
            if rec:
                if rec.error:
                    info.configure(text=f"This one stopped working: {rec.error}")
                    stop()
                else:
                    bar["value"] = min(100, 100 * (rec.level / 20000) ** 0.5)
                    if rec.level > 400:
                        ui["heard"] = True
                    if ui["testing"]:
                        left = ui["testing"] - time.time()
                        info.configure(text=f"Speak now... {max(0, left):.0f}")
                        if left <= 0:
                            ui["rec"] = ui["testing"] = None
                            info.configure(text="Now you should hear yourself.")
                            threading.Thread(target=play_test, args=(rec,), daemon=True).start()
                            win.after(4500, lambda: win.winfo_exists() and not ui["rec"] and listen())
                    elif ui["heard"]:
                        info.configure(text="✓ This microphone hears you.")
                    elif time.time() - ui["since"] > 3:
                        info.configure(text="Nothing heard yet. Try another one, check for a mute button, "
                                            + ("or press Windows settings and allow desktop apps to use the microphone."
                                               if os.name == "nt" else "or check your sound settings."))
            win.after(80, tick)

        def use():
            pick = lst.curselection()
            if not pick:
                return
            self.settings["microphone"] = ui["mics"][pick[0]][0]
            self.settings.save()
            rec = ui["rec"]
            stop()
            win.destroy()
            if rec:
                rec.thread.join(1)       # some microphones can't be opened twice
            self._note(f"Microphone: {self.settings['microphone']}")
            if self.live_mic:            # use the new one in the live too
                self._live_mic_off()
                self._live_mic_on()
            if then_record:
                self.start_voice(True)
            elif then:
                then()

        def closed():
            stop()
            win.destroy()
        win.protocol("WM_DELETE_WINDOW", closed)
        lst.bind("<<ListboxSelect>>", listen)
        row = ttk.Frame(box)
        row.pack(fill="x", pady=(12, 0))
        ttk.Button(row, text="Refresh", style="Small.TButton", command=refresh).pack(side="left")
        ttk.Button(row, text="Test", style="Small.TButton", command=test).pack(side="left", padx=4)
        if os.name == "nt":
            ttk.Button(row, text="Windows settings", style="Small.TButton",
                       command=lambda: os.startfile("ms-settings:privacy-microphone")).pack(side="left")
        ttk.Button(row, text="Use and record" if then_record else "Use this one", style="Accent.TButton", command=use).pack(side="right")
        ui.update(use=use, test=test, listen=listen)
        refresh()
        tick()

    def play_voice(self, mid):
        if self.hidden_by_eject:
            return
        if self.voice_playing[0] == mid and time.time() < self.voice_playing[1]:      # a second click stops it
            Player.stop()
            self.voice_playing = (None, 0)
            return
        path = self.voice_files.get(mid)
        if not path:
            self.voice_wanted = mid
            self._send(f"VOICE_GET:{mid}")
            return
        m = self._message_of(mid)
        try:
            Player.play(path)
            self.voice_playing = (mid, time.time() + (m["voice"]["secs"] if m else 0))
        except (OSError, RuntimeError) as e:
            self._note(f"Could not play the voice message: {e}")

    def song_clicked(self, fid):
        """[Play / Stop] on an MP3. The first time, it is fetched from the person who shared it."""
        if self.song_playing == fid and Player.song_on():
            Player.stop()
            self.song_playing = None
        elif self.song_wanted == fid and fid in self.song_loading:
            self.song_wanted = None              # clicked again while it was loading
        elif fid in self.song_loading:
            self.song_wanted = fid
        elif fid in self.my_shared_files or fid in self.song_files:
            self.play_song(fid)
        else:
            self.song_wanted = fid
            self.song_asked = (fid, time.time())
            self._send(f"/download {fid}")

    def play_song(self, fid):
        if self.hidden_by_eject:
            return
        path = self.song_files.get(fid) or self.my_shared_files.get(fid)
        try:
            if os.name == "nt" and fid not in self.song_files and (len(path) > 100 or not path.isascii()):
                folder = tempfile.mkdtemp(prefix="lan-link-")       # Windows' player can't open long names
                self.temp_files.append(folder)
                path = self.song_files[fid] = shutil.copyfile(path, os.path.join(folder, "song.mp3"))
            Player.play_mp3(path)
            self.song_playing, self.voice_playing = fid, (None, 0)
        except (OSError, RuntimeError) as e:
            self._note(f"Could not play this MP3: {e}")

    def _fetch_song_bg(self, info, session):
        """The same download as any other file, checksum included, but to a folder that is deleted later."""
        folder = tempfile.mkdtemp(prefix="lan-link-")
        self.temp_files.append(folder)
        t = {"name": "song.mp3", "path": os.path.join(folder, "song.mp3"), "cancel": False, "state": "active", "error": "", "quiet": True}
        self._download_bg(t, info)
        self.event_queue.put(("song", (session, info["fid"], t["path"] if t["state"] == "done" else None, t["error"])))

    def _decode_voice_bg(self, mid, data, session):
        try:
            raw = base64.b64decode(data, validate=True)[:MAX_VOICE_BYTES]
            folder = tempfile.mkdtemp(prefix="lan-link-")
            self.temp_files.append(folder)
            path = os.path.join(folder, "voice.wav")
            write_wav(path, adpcm_decode(raw))
            self.event_queue.put(("voice_ready", (session, mid, path)))
        except (OSError, ValueError) as e:
            self.event_queue.put(("chat", f"SYS_ALERT:** Could not open the voice message: {e} **"))

    # ------------------------------------------------------------------
    #  Game tables: chess and blackjack
    # ------------------------------------------------------------------
    def _on_table(self, s):
        gid = s["gid"]
        ui = self.tables.get(gid)
        alive = bool(ui and ui["win"].winfo_exists())
        if s.get("closed"):
            self.tables.pop(gid, None)
            if alive:
                ui["win"].destroy()
            return
        if s["game"] in ("chess", "pool") and s["my_turn"] and (not ui or not ui["state"].get("my_turn")):
            self._notify(TABLE_GAMES[s["game"]][0], "It's your move", important=not self._is_focused())
        if not alive:
            if not s.get("show") or self.hidden_by_eject:
                return
            ui = getattr(self, "_open_" + s["game"])(gid)
            self.tables[gid] = ui
        elif s.get("show"):
            ui["win"].lift()
        if s.get("left") is not None:
            s["ends"] = time.time() + s["left"]
        ui["state"] = s
        getattr(self, "_draw_" + s["game"])(ui)
        if "clock" in ui:
            self._show_clock(ui)

    def _table_window(self, gid, title):
        win = self._popup(title)
        win.resizable(False, False)

        def closed():
            # Closing the window keeps a player's seat. [Open] in the chat brings it back.
            ui = self.tables.pop(gid, None)
            if ui and (ui["state"].get("game") == "snake" or not ui["state"].get("playing")):
                self._send(f"/table_leave {gid}")
            win.destroy()
        win.protocol("WM_DELETE_WINDOW", closed)
        return win

    CHESS_CELL = 62

    def _open_chess(self, gid):
        win = self._table_window(gid, "Chess")
        t, cell = self.theme, self.CHESS_CELL
        side = ttk.Frame(win, padding=12)
        side.pack(side="right", fill="y")
        cv = tk.Canvas(win, width=cell * 8, height=cell * 8, highlightthickness=0)
        cv.pack(side="left", padx=12, pady=12)
        ui = {"win": win, "gid": gid, "cv": cv, "state": {}, "picked": None}
        ui["title"] = ttk.Label(side, font=("", 11, "bold"), wraplength=210, justify="left")
        ui["title"].pack(anchor="w")
        ui["info"] = ttk.Label(side, wraplength=210, justify="left", padding=(0, 6))
        ui["info"].pack(anchor="w")
        ui["clock"] = ttk.Label(side, font=("", 11, "bold"))
        ui["clock"].pack(anchor="w")
        row = ttk.Frame(side)
        row.pack(side="bottom", fill="x", pady=(8, 0))
        ui["draw"] = ttk.Button(row, text="Offer draw", style="Small.TButton", command=lambda: self._send(f"/table_do {gid} draw"))
        ui["draw"].pack(side="left")

        def resign():
            if ui["state"]["state"] == "open":
                self._send(f"/table_leave {gid}")
            elif messagebox.askyesno("Resign", "Give up this game of chess?", parent=win):
                self._send(f"/table_do {gid} resign")
        ui["resign"] = ttk.Button(row, text="Resign", style="Small.TButton", command=resign)
        ui["resign"].pack(side="left", padx=6)
        ui["moves"] = tk.Text(side, width=24, height=16, state="disabled", relief="flat", bg=t["chat_bg"], fg=t["chat_fg"],
                              highlightthickness=0, padx=8, pady=6, font=self.chat_font)
        ui["moves"].pack(fill="both", expand=True)
        cv.bind("<Button-1>", lambda e: self._chess_click(ui, e))
        return ui

    def _draw_chess(self, ui):
        s, cv, cell = ui["state"], ui["cv"], self.CHESS_CELL
        flip = s["you"] == "b"
        cv.delete("all")
        targets = {m[1] for m in s["legal"] if m[0] == ui["picked"]}
        font = ("Segoe UI Symbol" if os.name == "nt" else "DejaVu Sans", -int(cell * 0.74))
        glyphs = {"k": "♚", "q": "♛", "r": "♜", "b": "♝", "n": "♞", "p": "♟"}
        for sq in range(64):
            r, c = divmod(63 - sq if flip else sq, 8)
            x, y = c * cell, r * cell
            light = (r + c) % 2 == 0
            colour = "#EBD9B4" if light else "#A97C50"
            if sq == ui["picked"]:
                colour = "#F6E05E"
            elif s["last"] and sq in s["last"]:
                colour = "#D9CF6A" if light else "#B8A53F"
            if sq == s["check"]:
                colour = "#E5686A"
            cv.create_rectangle(x, y, x + cell, y + cell, fill=colour, width=0)
            if c == 0:
                cv.create_text(x + 3, y + 2, text=str(8 - sq // 8), anchor="nw", font=("", 8), fill="#5A3E20")
            if r == 7:
                cv.create_text(x + cell - 3, y + cell - 1, text="abcdefgh"[sq % 8], anchor="se", font=("", 8), fill="#5A3E20")
            piece = s["board"][sq]
            mx, my = x + cell // 2, y + cell // 2
            if piece != ".":
                white = piece.isupper()
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):      # an outline, so both colours stand out
                    cv.create_text(mx + dx, my + dy, text=glyphs[piece.lower()], font=font, fill="#1B1B1B" if white else "#D8D8D8")
                cv.create_text(mx, my, text=glyphs[piece.lower()], font=font, fill="#FFFFFF" if white else "#1B1B1B")
            if sq in targets:
                d = 9 if piece == "." else cell // 2 - 3
                cv.create_oval(mx - d, my - d, mx + d, my + d, fill="#3C8D4F" if piece == "." else "", outline="#3C8D4F", width=4)
        if s["state"] == "open":
            title, info = "Waiting for an opponent", "Anyone in the room can press [Join] in the chat."
        else:
            title = f"♔ {s['names'][0]}\n♚ {(s['names'] + ['nobody'])[1]}"
            info = s["result"] or ("Your move" if s["my_turn"] else f"{s['names'][0 if s['white'] else 1]} to move")
            if s["check"] is not None and not s["result"]:
                info += " (check!)"
            if s["offered"]:
                info += "\nYour opponent offers a draw."
            if not s["you"] and not s["result"]:
                info += "\nYou are watching."
        ui["title"].configure(text=title)
        ui["info"].configure(text=info)
        ui["draw"].configure(text="Accept draw" if s["offered"] else "Offer draw")
        ui["resign"].configure(text="Close table" if s["state"] == "open" else "Resign")
        for b, on in ((ui["draw"], s["you"] and s["state"] == "playing"), (ui["resign"], s["you"] and s["state"] != "over")):
            b.state(["!disabled" if on else "disabled"])
        box, h = ui["moves"], s["history"]
        box.configure(state="normal")
        box.delete("1.0", "end")
        for i in range(0, len(h), 2):
            box.insert("end", f"{i // 2 + 1:>3}. {h[i]:<8}{h[i + 1] if i + 1 < len(h) else ''}\n")
        box.configure(state="disabled")
        box.see("end")

    def _chess_click(self, ui, event):
        s = ui["state"]
        if not s.get("my_turn"):
            return
        c, r = event.x // self.CHESS_CELL, event.y // self.CHESS_CELL
        if not (0 <= c < 8 and 0 <= r < 8):
            return
        sq = r * 8 + c
        if s["you"] == "b":
            sq = 63 - sq
        moves = [m for m in s["legal"] if m[0] == ui["picked"] and m[1] == sq]
        if moves:
            start, ui["picked"] = ui["picked"], None
            if len(moves) > 1:       # a pawn reached the last row
                menu = self._menu()
                for p, label in (("q", "Queen"), ("r", "Rook"), ("b", "Bishop"), ("n", "Knight")):
                    menu.add_command(label=label, command=lambda p=p: self._send(f"/table_do {ui['gid']} move {start} {sq} {p}"))
                menu.tk_popup(event.x_root, event.y_root)
            else:
                self._send(f"/table_do {ui['gid']} move {start} {sq}")
        else:
            ui["picked"] = sq if any(m[0] == sq for m in s["legal"]) else None
        self._draw_chess(ui)

    def _open_blackjack(self, gid):
        win = self._table_window(gid, "Blackjack (play chips)")
        cv = tk.Canvas(win, width=780, height=430, bg="#1F6B43", highlightthickness=0)
        cv.pack()
        row = ttk.Frame(win, padding=10)
        row.pack(fill="x")
        ui = {"win": win, "gid": gid, "cv": cv, "state": {}, "buttons": {}}
        for key, label in (("bet 10", "Bet 10"), ("bet 25", "Bet 25"), ("bet 50", "Bet 50"), ("bet 100", "Bet 100"),
                           ("hit", "Hit"), ("stand", "Stand"), ("double", "Double")):
            b = ttk.Button(row, text=label, width=8, command=lambda k=key: self._send(f"/table_do {gid} {k}"))
            b.pack(side="left", padx=2)
            ui["buttons"][key] = b
        ui["leave"] = ttk.Button(row, text="Leave table", command=lambda: self._send(f"/table_leave {gid}"))
        ui["leave"].pack(side="right")
        return ui

    @staticmethod
    def _draw_card(cv, x, y, card):
        cv.create_rectangle(x, y, x + 44, y + 62, fill="#FFFFFF" if card != "?" else "#2B4C8C", outline="#22303C")
        if card == "?":
            cv.create_rectangle(x + 5, y + 5, x + 39, y + 57, outline="#9DB7E8")
            return
        colour = "#C62828" if card[-1] in "HD" else "#1B1B1B"
        cv.create_text(x + 5, y + 3, text=card[:-1], anchor="nw", fill=colour, font=("", 12, "bold"))
        cv.create_text(x + 25, y + 40, text={"S": "♠", "H": "♥", "D": "♦", "C": "♣"}[card[-1]], fill=colour, font=("", 20))

    def _draw_blackjack(self, ui):
        s, cv = ui["state"], ui["cv"]
        cv.delete("all")
        cv.create_text(390, 18, text="Dealer" + (f"  {s['dealer_total']}" if s["dealer"] else ""), fill="#FFFFFF", font=("", 12, "bold"))
        x = 390 - len(s["dealer"]) * 24
        for i, card in enumerate(s["dealer"]):
            self._draw_card(cv, x + i * 48, 34, card)
        seats = s["seats"]
        me = next((p for p in seats if p["you"]), None)
        left = ""
        if s.get("ends") and s["state"] != "over":
            left = f"   {max(0, int(s['ends'] - time.time() + 0.5))}s"
        turn = next((p["name"] for p in seats if p["turn"]), "")
        text = s["result"] or {"bet": "Waiting for the other bets" if me and me["bet"] else "Place your bets",
                               "play": "Your turn: hit, stand or double" if s["my_turn"] else f"{turn} is playing",
                               "done": "Next round in a moment"}[s["phase"]] + left
        cv.create_text(390, 130, text=text, fill="#FFE08A", font=("", 14, "bold"))
        cv.create_text(390, 152, text="Dealer stands on 17. Blackjack pays 3 to 2. Chips are only for fun.", fill="#A9D3BC", font=("", 9))
        width = 780 // max(3, min(6, len(seats)))
        for i, p in enumerate(seats):
            x0 = i * width + (780 - width * len(seats)) // 2
            cv.create_rectangle(x0 + 5, 180, x0 + width - 5, 420, outline="#FFE08A" if p["turn"] else "#3E8C63", width=3 if p["turn"] else 1)
            mid = x0 + width // 2
            cv.create_text(mid, 196, text=p["name"][:14] + (" (you)" if p["you"] else ""), fill="#FFFFFF", font=("", 10, "bold"))
            cv.create_text(mid, 214, text=f"{p['chips']} chips" + (f", bet {p['bet']}" if p["bet"] else ""), fill="#CDE9DA", font=("", 9))
            n = len(p["cards"])
            step = min(48, (width - 64) // max(1, n - 1)) if n > 1 else 0
            start = mid - (step * (n - 1) + 44) // 2
            for k, card in enumerate(p["cards"]):
                self._draw_card(cv, start + k * step, 236 + (k % 2) * 8, card)
            if n:
                cv.create_text(mid, 330, text=str(p["total"]), fill="#FFFFFF", font=("", 16, "bold"))
            if p["result"]:
                cv.create_text(mid, 370, text=p["result"], fill="#FFE08A", font=("", 11, "bold"), width=width - 16, justify="center")
        for key, b in ui["buttons"].items():
            if key.startswith("bet"):
                on = me and s["phase"] == "bet" and not me["bet"] and me["chips"] >= int(key[4:])
            else:
                on = s["my_turn"] and (key != "double" or (len(me["cards"]) == 2 and me["chips"] >= me["bet"]))
            b.state(["!disabled" if on and s["state"] != "over" else "disabled"])
        ui["leave"].state(["!disabled" if me and s["state"] != "over" else "disabled"])

    # ------------------------------------------------------------------
    #  Pictures in the chat
    # ------------------------------------------------------------------
    def _want_photo(self, mid):
        """Fetch the pictures in the chat one at a time, newest first."""
        if mid not in self.photo_data and mid not in self.photo_queue:
            self.photo_queue.append(mid)
        self._next_photo()

    def _next_photo(self):
        while self.photo_queue and not self.photo_busy:
            mid = self.photo_queue.pop()
            if self._message_of(mid):
                self.photo_busy = mid
                self._send(f"PHOTO_GET:{mid}")

    def _photo_bg(self, mid, b64, session):
        """Check a picture that arrived and make the small version for the chat."""
        png, data, error = b"", b"", ""
        try:
            data = base64.b64decode(b64, validate=True)
            size = jpeg_size(data)
            if not data:
                error = "this picture is too old and is no longer stored"
            elif not size or max(size) > 2000:
                error = "this picture is damaged"
            else:
                png = convert_picture(data, 340, 260)
        except (OSError, ValueError) as e:
            error = str(e)
        self.event_queue.put(("photo_ready", (session, mid, data, png, error)))

    def _photo_ready(self, session, mid, data, png, error):
        if session != self.session_no:
            return
        if self.photo_busy == mid:
            self.photo_busy = None
        m = self._message_of(mid)
        if m:
            self.photo_data[mid] = data
            self.photo_errors[mid] = error
            if png:
                self.thumbs[mid] = tk.PhotoImage(master=self.root, data=base64.b64encode(png))
            if m.get("gc"):
                self._show_groups()
            else:
                self._update_message(m)
        self._next_photo()

    def open_photo(self, mid):
        """Show a picture large. A click anywhere or Esc closes it."""
        data = self.photo_data.get(mid)
        if not data or self.photo_errors.get(mid) or self.hidden_by_eject:
            return
        room = int(self.root.winfo_screenwidth() * 0.9), int(self.root.winfo_screenheight() * 0.8)

        def work():
            try:
                self.event_queue.put(("photo_open", (mid, convert_picture(data, *room))))
            except OSError as e:
                self.event_queue.put(("chat", f"SYS_ALERT:** Could not open the picture: {e} **"))
        threading.Thread(target=work, daemon=True).start()

    def _show_photo(self, mid, png):
        m, data = self._message_of(mid), self.photo_data.get(mid)
        if not m or not data or self.hidden_by_eject:
            return
        if self.photo_win and self.photo_win.winfo_exists():
            self.photo_win.destroy()
        win = self.photo_win = self._popup(f"Picture from {m['user']}")
        win.resizable(False, False)
        win.configure(bg="#101114")
        win.image = tk.PhotoImage(master=win, data=base64.b64encode(png))
        pic = tk.Label(win, image=win.image, bg="#101114", cursor="hand2", bd=0)
        pic.pack()
        row = tk.Frame(win, bg="#101114")
        row.pack(fill="x", padx=10, pady=8)

        def save():
            path = self._pick("asksaveasfilename", parent=win, title="Save picture", defaultextension=".jpg",
                                                initialfile=f"LAN-Link_{m['user']}_{mid}.jpg", filetypes=[("JPEG picture", "*.jpg")])
            if path:
                try:
                    with open(path, "wb") as f:
                        f.write(data)
                    self._note(f"Picture saved to {path}")
                except OSError as e:
                    self._note(f"Could not save the picture: {e}")
        ttk.Button(row, text="Save picture", style="Small.TButton", command=save).pack(side="right")
        text = tk.Label(row, text=m["text"] or "Click the picture or press Esc to close", bg="#101114", fg="#C9CDD6",
                        wraplength=max(200, win.image.width() - 160), justify="left")
        text.pack(side="left")
        for w in (pic, row, text):
            w.bind("<Button-1>", lambda e: win.destroy())
        win.bind("<Escape>", lambda e: win.destroy())
        win.update_idletasks()
        x = max(0, (win.winfo_screenwidth() - win.winfo_reqwidth()) // 2)
        y = max(0, (win.winfo_screenheight() - win.winfo_reqheight()) // 2 - 30)
        win.geometry(f"+{x}+{y}")
        win.focus_force()

    def _send_photo_bg(self, make, caption, session, gc=None):
        """make() returns the JPEG. It runs here, away from the window, because it can take a moment."""
        line = error = ""
        try:
            line = "PHOTO:" + json.dumps({"data": base64.b64encode(make()).decode("ascii"), "text": caption, "gc": gc})
        except Exception as e:
            error = f"The picture could not be sent: {e}"
        self.event_queue.put(("send_ready", (session, line, error, "The picture was not sent because you are offline")))

    def send_picture_file(self, gc=None):
        if not self.connected:
            return
        path = self._pick("askopenfilename", title="Choose a picture to send", parent=self.root,
                                          filetypes=[("Pictures", "*.jpg *.jpeg *.png *.gif *.bmp *.webp *.tif *.tiff"), ("All files", "*.*")])
        if not path:
            return

        def make():
            if os.path.getsize(path) > 60_000_000:
                raise OSError("the file is too big")
            with open(path, "rb") as f:
                return make_photo(f.read())
        threading.Thread(target=self._send_photo_bg, args=(make, "", self.session_no, gc), daemon=True).start()

    # ------------------------------------------------------------------
    #  Camera
    # ------------------------------------------------------------------
    def open_camera(self, gc=None):
        if self.camera_win and self.camera_win.winfo_exists():
            self.camera_win.gc = gc
            self.camera_win.lift()
            return
        if not self.connected or self.hidden_by_eject:
            return
        if self.live_cam:
            self._note("Your camera is on in the live or call. Turn it off there first")
            return
        win = self.camera_win = self._popup("Camera")
        win.gc = gc              # the group chat it is for, or None
        win.resizable(False, False)
        box = ttk.Frame(win, padding=14)
        box.pack()
        ui = win.ui = {"cam": None, "shot": None, "index": self.settings["camera"], "tried": 0, "box": box}

        def closed():
            if ui["cam"]:
                ui["cam"].stopping.set()
            win.destroy()
        win.protocol("WM_DELETE_WINDOW", closed)
        win.bind("<Escape>", lambda e: closed())
        ui["close"] = closed
        ui["info"] = ttk.Label(box, text="Starting the camera...", wraplength=560, justify="left")
        ui["info"].pack(anchor="w", pady=(0, 8))

        def loaded():       # OpenCV is loaded in the background, the window waits for it here
            if not win.winfo_exists():
                return
            if result == ["wait"]:
                win.after(80, loaded)
            elif result[0] is None:
                self._camera_install_screen(win)
            else:
                self._camera_screen(win, result[0])
        result = ["wait"]
        threading.Thread(target=lambda: result.__setitem__(0, load_camera_module()), daemon=True).start()
        loaded()

    def _camera_install_screen(self, win):
        ui = win.ui
        why = ADDON_ERRORS.get("camera")
        ui["info"].configure(text=(f"The camera add-on is there, but it could not be loaded: {why}\n\n" if why else "") +
                                  "Using the camera needs a free add-on called OpenCV (about 50 MB). "
                                  "LAN-Link can install it for you now. This is only needed once.\n\n"
                                  "Or do it yourself in Thonny: Tools > Manage packages, search for opencv-python, Install.")
        btn = ui["install"] = ttk.Button(ui["box"], text="Install camera support", style="Accent.TButton")
        btn.pack(anchor="e")

        def go():
            btn.state(["disabled"])
            ui["info"].configure(text="Installing... this can take a few minutes. You can keep chatting.")
            result = []
            threading.Thread(target=lambda: result.append(install_addon("camera")), daemon=True).start()

            def wait():
                if not win.winfo_exists():
                    return
                if not result:
                    win.after(200, wait)
                elif result[0]:
                    ui["info"].configure(text=f"That did not work: {result[0]}")
                    btn.state(["!disabled"])
                else:
                    btn.destroy()
                    self._camera_screen(win, load_camera_module())
            wait()
        btn.configure(command=go)

    def _camera_screen(self, win, cv2):
        ui, box = win.ui, win.ui["box"]
        blank = tk.PhotoImage(master=win, width=560, height=315)
        view = tk.Label(box, image=blank, bg="#101114", bd=0)
        view.image = blank
        view.pack()
        cap_row = ttk.Frame(box)
        cap_row.pack(fill="x", pady=(10, 0))
        ttk.Label(cap_row, text="Text with it:").pack(side="left")
        caption = ttk.Entry(cap_row)
        caption.pack(side="left", fill="x", expand=True, padx=(8, 0))
        row = ttk.Frame(box)
        row.pack(fill="x", pady=(10, 0))
        other = ttk.Button(row, text="Other camera", style="Small.TButton")
        other.pack(side="left")
        main = ttk.Button(row, text="Take picture", style="Accent.TButton")
        main.pack(side="right")
        again = ttk.Button(row, text="Retake")

        def start(index):
            if ui["cam"]:
                ui["cam"].stopping.set()
            ui["index"], ui["old"] = index, ui["cam"]
            ui["cam"] = Camera(cv2, index)
            ui["info"].configure(text=f"Starting camera {index + 1}...")

        def next_camera():
            ui["tried"] = 0
            start((ui["index"] + 1) % 5)

        def take():
            if ui["shot"] is None:
                cam = ui["cam"]
                if cam.frame is None or cam.error:
                    return
                ui["shot"] = cam.frame.copy()
                cam.stopping.set()          # the camera is off while you decide
                show(ui["shot"], False)
                ui["info"].configure(text=f"Send this picture to {self._group_name(win.gc)}?")
                main.configure(text="Send")
                again.pack(side="right", padx=6)
                other.state(["disabled"])
            else:
                shot, text = ui["shot"], caption.get().strip()

                def make():
                    for side in (1600, 1280, 960, 640):
                        out = frame_to_file(cv2, shot, side, side, "jpeg")
                        if len(out) <= MAX_PHOTO_BYTES:
                            break
                    return out
                self.settings["camera"] = ui["index"]
                self.settings.save()
                threading.Thread(target=self._send_photo_bg, args=(make, text, self.session_no, win.gc), daemon=True).start()
                ui["close"]()

        def retake():
            ui["shot"] = None
            again.pack_forget()
            main.configure(text="Take picture")
            other.state(["!disabled"])
            start(ui["index"])

        def show(frame, mirror):
            small = fit_frame(cv2, frame, 560, 420)
            if mirror:
                small = cv2.flip(small, 1)      # like a mirror. The picture that is sent is not flipped
            h, w = small.shape[:2]
            ppm = b"P6 %d %d 255\n" % (w, h) + cv2.cvtColor(small, cv2.COLOR_BGR2RGB).tobytes()
            view.image = tk.PhotoImage(master=win, data=ppm, format="ppm")
            view.configure(image=view.image)

        def tick():
            if not win.winfo_exists():
                return
            cam = ui["cam"]
            if ui["shot"] is None:
                if cam.error:
                    if ui["tried"] < 3:         # look for a camera that works
                        ui["tried"] += 1
                        start((ui["index"] + 1) % 4)
                    else:
                        ui["info"].configure(text=f"No working camera was found. {no_camera_reason()} Then press Other camera to try again.")
                elif cam.frame is not None:
                    ui["tried"] = 3
                    show(cam.frame, True)
                    ui["info"].configure(text=f"Camera {ui['index'] + 1}. Nobody sees this until you press Send.")
            win.after(50, tick)
        other.configure(command=next_camera)
        main.configure(command=take)
        again.configure(command=retake)
        ui.update(take=take, retake=retake, next=next_camera, caption=caption)
        start(ui["index"])
        tick()

    # ------------------------------------------------------------------
    #  Add-ons
    # ------------------------------------------------------------------
    def open_addons(self, install=None):
        """The list of optional modules. With 'install', that one is started at once."""
        if self.hidden_by_eject:
            return
        if self.addons_win and self.addons_win.winfo_exists():
            self.addons_win.lift()
        else:
            win = self.addons_win = self._popup("Add-ons")
            win.resizable(False, False)
            win.bind("<Escape>", lambda e: win.destroy())
            box = ttk.Frame(win, padding=16)
            box.pack(fill="both", expand=True)
            box.columnconfigure(0, weight=1)
            ttk.Label(box, text="Free extras that LAN-Link can install for you. They need the internet once, and they work "
                                "straight away without a restart.", wraplength=470, justify="left").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))
            win.rows = {}
            for i, (name, (_package, title, about, _linux)) in enumerate(ADDONS.items()):
                part = ttk.Frame(box)
                part.grid(row=i + 1, column=0, sticky="ew", pady=6)
                ttk.Label(part, text=title, font=("", 10, "bold")).pack(anchor="w")
                info = ttk.Label(part, text=about, style="Muted.TLabel", wraplength=350, justify="left")
                info.pack(anchor="w")
                info.bind("<Button-1>", lambda e, n=name: self._copy_command(n))
                btn = ttk.Button(box, text="Install", width=13, command=lambda n=name: self.install_addons([n]))
                btn.grid(row=i + 1, column=1, sticky="e", padx=(14, 0))
                win.rows[name] = (info, btn)
            win.all_btn = ttk.Button(box, text="Install all", style="Accent.TButton", command=lambda: self.install_addons(list(ADDONS)))
            win.all_btn.grid(row=len(ADDONS) + 1, column=0, columnspan=2, sticky="e", pady=(12, 0))
            self._show_addons()
            if not _camera_module and addon_installed("camera"):        # it is there, but does it work? That takes a second to find out
                done = []
                threading.Thread(target=lambda: (load_camera_module(), done.append(1)), daemon=True).start()

                def checked():
                    if not win.winfo_exists():
                        return
                    if not done:
                        win.after(150, checked)
                    elif "camera" in ADDON_ERRORS and not self.addon_state.get("camera"):
                        win.rows["camera"][1].configure(text="Repair")
                        win.rows["camera"][1].state(["!disabled"])
                        win.rows["camera"][0].configure(text=f"It is there, but it can't be loaded: {ADDON_ERRORS['camera']}")
                checked()
        if install:
            self.install_addons([install])

    def _show_addons(self):
        """Bring the add-ons window up to date."""
        win = self.addons_win
        if not (win and win.winfo_exists()):
            return
        missing = 0
        for name, (info, btn) in win.rows.items():
            state = self.addon_state.get(name, "")
            about = ADDONS[name][2]
            if state in ("Waiting...", "Installing..."):
                btn.configure(text=state)
                btn.state(["disabled"])
            elif addon_installed(name) and not state:
                btn.configure(text="✓ Installed")
                btn.state(["disabled"])
            else:
                missing += 1
                btn.configure(text="Try again" if state else "Repair" if name in ADDON_ERRORS else "Install")
                btn.state(["!disabled"])
                if name in ADDON_ERRORS:
                    about = f"It is there, but it can't be loaded: {ADDON_ERRORS[name]}"
                if state:
                    about = f"That did not work: {state}"
                    if TYPE_THIS in state:
                        about += "\nClick here to copy the command. When it is done, press Try again."
            info.configure(text=about, cursor="hand2" if TYPE_THIS in state else "")
        win.all_btn.state(["!disabled" if missing else "disabled"])

    def _copy_command(self, name):
        command = self.addon_state.get(name, "").partition(TYPE_THIS)[2]
        if command:
            self.root.clipboard_clear()
            self.root.clipboard_append(command)
            self.addons_win.rows[name][0].configure(text=f"Copied: {command}\nPaste it in a terminal. When it is done, press Try again.")

    def install_addons(self, names):
        for name in names:
            if self.addon_state.get(name) not in ("Waiting...", "Installing...") and (self.addon_state.get(name) or not addon_installed(name)):
                self.addon_state[name] = "Waiting..."
                self.addon_queue.append(name)
        self._show_addons()
        if self.addon_queue and not self.addon_busy:
            self._next_addon()

    def _next_addon(self):
        if not self.addon_queue:
            self.addon_busy = False
            return
        self.addon_busy = True
        name = self.addon_queue.pop(0)
        self.addon_state[name] = "Installing..."
        self._show_addons()
        result = []

        def work():
            try:
                result.append(install_addon(name))
            except Exception as e:
                result.append(str(e) or "unknown error")
        threading.Thread(target=work, daemon=True).start()

        def wait():
            if not result:
                self.root.after(200, wait)
                return
            self.addon_state[name] = result[0]
            if not result[0]:
                self._addon_ready(name)
            self._show_addons()
            self._next_addon()
        wait()

    def _addon_ready(self, name):
        """Start using an add-on that was just installed."""
        if name == "crypto":
            self.identity = load_or_create_identity()
            self.identity_fp = fingerprint_of(_public_raw(self.identity.public_key()))
            server = self.room_server
            if server and server.identity is None:
                server.fingerprint = self.identity_fp
                server.identity = self.identity
            self._show_encrypt_option()
            if self.displayed_rooms:
                self._apply_filter()
        elif name == "sound" and self._live_me() and self.live_out is None:
            self._live_speaker_on()
        elif name == "pynput" and self.global_listener is None:
            self._start_global_listener()

    def _show_encrypt_option(self):
        self.encrypt_chk.configure(text="Encrypted room (joiners need the encryption add-on)" if HAS_CRYPTO else "Encrypted room (needs a free add-on)",
                                   state="normal" if HAS_CRYPTO else "disabled")
        if HAS_CRYPTO:
            self.encrypt_btn.grid_remove()

    # ------------------------------------------------------------------
    #  Server Settings: the host's window for people and permissions
    # ------------------------------------------------------------------
    def _can(self, right):
        """Whether the room lets me do this. The room itself checks it again."""
        me = next((u for u in self.users if u["uid"] == self.my_uid), None)
        if not me:
            return False
        if "can" in me:
            return right in me["can"]
        return me["op"] or RIGHTS[right][0] == "everyone"        # the host still runs an older version

    def open_control(self, uid=None):
        if not (self.is_host and self.room_server and self.connected) or self.hidden_by_eject:
            if self.connected and not self.hidden_by_eject:
                self._send("/perms")
            return
        if self.control_win and self.control_win.winfo_exists():
            self.control_win.lift()
        else:
            self._build_control()
        if uid is not None:
            self.control_win.uid = uid
        self._show_control()

    def _build_control(self):
        t = self.theme
        win = self.control_win = self._popup("Server Settings")
        win.resizable(False, False)
        win.bind("<Escape>", lambda e: win.destroy())
        win.uid = None
        box = ttk.Frame(win, padding=16)
        box.pack(fill="both", expand=True)

        left = ttk.Frame(box)
        left.pack(side="left", fill="y", padx=(0, 18))
        ttk.Label(left, text="People", font=("", 10, "bold")).pack(anchor="w", pady=(0, 4))
        lst = win.people = tk.Listbox(left, width=30, height=12, activestyle="none", exportselection=False, relief="flat", highlightthickness=0,
                                      bg=t["field"], fg=t["fg"], selectbackground=t["accent"], selectforeground=t["accent_fg"])
        lst.pack(fill="both", expand=True)

        def pick(_event):
            chosen = lst.curselection()
            if chosen:
                win.uid = win.shown[chosen[0]]
                self._show_control()
        lst.bind("<<ListboxSelect>>", pick)
        win.buttons = {}

        def act(what):
            u = self._control_user()
            if not u:
                return
            if what == "warn":
                self._ask_warning(u["name"], win)
                return
            if what == "ban" and not messagebox.askyesno("Ban user", f"Ban {u['name']} from this room?", parent=win):
                return
            self._send({"op": "/unop " if u["op"] else "/op ", "mute": "/unmute " if u["muted"] else "/mute ",
                        "kick": "/kick ", "ban": "/ban "}[what] + u["name"])
        for what, label in (("op", "Make operator"), ("warn", "Warn..."), ("mute", "Mute"), ("kick", "Kick"), ("ban", "Ban")):
            b = win.buttons[what] = ttk.Button(left, text=label, style="Small.TButton", command=lambda w=what: act(w))
            b.pack(fill="x", pady=(6 if what == "op" else 3, 0))

        right = ttk.Frame(box)
        right.pack(side="left", fill="both")
        ttk.Label(right, text="Who can...", font=("", 10, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 4))
        ttk.Label(right, text="In this room", font=("", 10, "bold")).grid(row=0, column=1, sticky="w")
        win.who = ttk.Label(right, font=("", 10, "bold"), width=20)
        win.who.grid(row=0, column=2, sticky="w", padx=(8, 0))
        win.rules, win.own = {}, {}

        def set_rule(r):
            self._send(f"/allow {r} {next(k for k, v in RIGHT_LEVELS.items() if v == win.rules[r].get())}")

        def set_own(r):
            u = self._control_user()
            if u:
                self._send(f"/permit {r} {next(k for k, v in OWN_RIGHTS.items() if v == win.own[r].get())} {u['name']}")
        for i, (r, (_default, _verb, label)) in enumerate(RIGHTS.items(), 1):
            ttk.Label(right, text=label).grid(row=i, column=0, sticky="w", padx=(0, 12), pady=2)
            c = win.rules[r] = ttk.Combobox(right, state="readonly", width=16, values=[v for k, v in RIGHT_LEVELS.items() if k != "everyone" or r not in POWERS])
            c.grid(row=i, column=1, pady=2)
            c.bind("<<ComboboxSelected>>", lambda e, r=r: set_rule(r))
            if r not in POWERS:
                c = win.own[r] = ttk.Combobox(right, state="readonly", width=16, values=list(OWN_RIGHTS.values()))
                c.grid(row=i, column=2, padx=(8, 0), pady=2)
                c.bind("<<ComboboxSelected>>", lambda e, r=r: set_own(r))
        last = ttk.Frame(right)
        last.grid(row=len(RIGHTS) + 1, column=0, columnspan=3, sticky="ew", pady=(12, 0))
        win.locked, win.quiet, win.board = tk.BooleanVar(win), tk.BooleanVar(win), tk.BooleanVar(win)
        ttk.Checkbutton(last, text="Whiteboard", variable=win.board,
                        command=lambda: self._send("/whiteboard " + ("on" if win.board.get() else "off"))).pack(side="left", padx=(0, 10))
        ttk.Checkbutton(last, text="Lock the room", variable=win.locked,
                        command=lambda: self._send("/lock" if win.locked.get() else "/unlock")).pack(side="left")
        ttk.Checkbutton(last, text="Mute new people", variable=win.quiet,
                        command=lambda: self._send("/config join_muted " + ("on" if win.quiet.get() else "off"))).pack(side="left", padx=10)
        ttk.Button(last, text="Unmute everyone", style="Small.TButton", command=lambda: self._send("/unmuteall")).pack(side="right")
        ttk.Button(last, text="Mute everyone", style="Small.TButton", command=lambda: self._send("/muteall")).pack(side="right", padx=4)

    def _control_user(self):
        """The person picked in the window, or None (also for the host, who can always do everything)."""
        return next((u for u in self.users if u["uid"] == self.control_win.uid and not u["host"]), None)

    def _show_control(self):
        win = self.control_win
        if not (win and win.winfo_exists() and self.room_server):
            return
        shown = [u["uid"] for u in self.users]
        if win.uid not in shown:
            win.uid = next((u["uid"] for u in self.users if not u["host"]), None)
        win.shown = shown
        top = win.people.yview()[0]
        win.people.delete(0, "end")
        for i, u in enumerate(self.users):
            role = "host" if u["host"] else "operator" if u["op"] else ""
            notes = ", ".join(n for n in (role, "muted" if u["muted"] else "", self._warned(u)) if n)
            win.people.insert("end", (" ★ " if u["op"] else "   ") + u["name"] + (f"  ({notes})" if notes else ""))
            if u["uid"] == win.uid:
                win.people.selection_set(i)
        win.people.yview_moveto(top)
        u = self._control_user()
        name = u["name"] if u else ""
        win.who.configure(text=name if len(name) < 20 else name[:18] + "...")
        for b in win.buttons.values():
            b.state(["!disabled" if u else "disabled"])
        win.buttons["op"].configure(text="Remove operator" if u and u["op"] else "Make operator")
        win.buttons["mute"].configure(text="Unmute" if u and u["muted"] else "Mute")
        for r, c in win.rules.items():
            c.set(RIGHT_LEVELS[self.room_server.rights[r]])
        for r, c in win.own.items():
            c.configure(state="readonly" if u else "disabled")
            c.set(OWN_RIGHTS[{None: "auto", True: "yes", False: "no"}[u.get("own", {}).get(r)]] if u else "")
        win.locked.set(self.room_server.is_locked)
        win.quiet.set(self.room_server.join_muted)
        win.board.set(self.room_server.board_on)

    # ------------------------------------------------------------------
    #  Pong
    # ------------------------------------------------------------------
    def _game_window(self, gid, title, width, height, bg):
        win = self._table_window(gid, title)
        top = ttk.Frame(win, padding=(12, 10, 12, 0))
        top.pack(fill="x")
        ui = {"win": win, "gid": gid, "state": {}}
        ui["give_up"] = ttk.Button(top, text="Give up", style="Small.TButton", command=lambda: self._give_up(ui))
        ui["give_up"].pack(side="right")
        ui["title"] = ttk.Label(top, font=("", 11, "bold"))
        ui["title"].pack(anchor="w")
        ui["info"] = ttk.Label(top, wraplength=width - 290, justify="left")
        ui["info"].pack(anchor="w")
        ui["clock"] = ttk.Label(top, font=("", 11, "bold"))
        ui["clock"].pack(anchor="w")
        ui["top"] = top
        ui["cv"] = tk.Canvas(win, width=width, height=height, bg=bg, highlightthickness=0)
        ui["cv"].pack(padx=12, pady=12)
        return ui

    def _give_up(self, ui):
        if ui["state"].get("state") == "open":
            self._send(f"/table_leave {ui['gid']}")
        elif messagebox.askyesno("Give up", "Give up this game?", parent=ui["win"]):
            self._send(f"/table_do {ui['gid']} resign")

    def _game_labels(self, ui, info):
        s = ui["state"]
        ui["title"].configure(text=" vs ".join(s["names"]) if len(s["names"]) > 1 else "Waiting for an opponent")
        ui["info"].configure(text="Anyone in the room can press [Join] in the chat." if s["state"] == "open" else s["result"] or info)
        ui["give_up"].configure(text="Close table" if s["state"] == "open" else "Give up")
        ui["give_up"].state(["!disabled" if s["playing"] and s["state"] != "over" else "disabled"])

    def _open_pong(self, gid):
        ui = self._game_window(gid, "Pong", PONG_W, PONG_H, "#10131A")
        cv, win = ui["cv"], ui["win"]
        cv.create_line(PONG_W / 2, 0, PONG_W / 2, PONG_H, dash=(8, 10), fill="#3A4254", width=3)
        ui["score"] = [cv.create_text(PONG_W / 2 + d, 44, text="0", fill="#5B657C", font=("", 36, "bold")) for d in (-70, 70)]
        ui["pads"] = [cv.create_rectangle(0, 0, 0, 0, fill=c, width=0) for c in ("#5AA9FF", "#FF8A5A")]
        ui["ball"] = cv.create_oval(0, 0, 0, 0, fill="#FFFFFF", width=0)
        ui["note"] = cv.create_text(PONG_W / 2, PONG_H / 2 + 60, fill="#E8ECF5", font=("", 16, "bold"))
        ui.update(live=None, mine=PONG_H / 2, keys=set(), sent=None, sent_at=0, drawn=time.perf_counter())
        cv.bind("<Motion>", lambda e: ui.update(mine=e.y))
        cv.bind("<B1-Motion>", lambda e: ui.update(mine=e.y))
        for key, way in (("Up", -1), ("Down", 1), ("w", -1), ("s", 1)):
            win.bind(f"<KeyPress-{key}>", lambda e, way=way: ui["keys"].add(way))
            win.bind(f"<KeyRelease-{key}>", lambda e, way=way: ui["keys"].discard(way))
        win.bind("<FocusOut>", lambda e: ui["keys"].clear())
        win.focus_set()
        self._pong_frame(ui)
        return ui

    def _draw_pong(self, ui):
        s = ui["state"]
        self._game_labels(ui, f"First to {PONG_GOAL}. Move your bat with the mouse, or W and S, or the arrow keys." if s["playing"] else "You are watching.")

    def _pong_frame(self, ui):
        """Draw pong about 60 times a second, guessing where the ball is between two messages."""
        cv, s = ui["cv"], ui["state"]
        if not cv.winfo_exists():
            return
        now = time.perf_counter()
        dt, ui["drawn"] = min(0.1, now - ui["drawn"]), now
        live = ui["live"]
        seat = s.get("seat")
        if s.get("state") == "playing" and seat is not None:
            ui["mine"] = min(PONG_H - PONG_PAD / 2, max(PONG_PAD / 2, ui["mine"] + sum(ui["keys"]) * 620 * dt))
            y = round(ui["mine"])
            if y != ui["sent"] and now - ui["sent_at"] > 0.03 and self.connected:
                self._send(f"PAD:{ui['gid']}:{y}")
                ui.update(sent=y, sent_at=now)
        if live:
            x, y, vx, vy = live["b"]
            ahead = min(0.12, now - live["at"])
            x, y = x + vx * ahead, y + vy * ahead
            y = min(PONG_H - PONG_BALL, max(PONG_BALL, y))
            cv.coords(ui["ball"], x - PONG_BALL, y - PONG_BALL, x + PONG_BALL, y + PONG_BALL)
            for i in (0, 1):
                py = ui["mine"] if i == seat and s["state"] == "playing" else live["p"][i]
                cv.coords(ui["pads"][i], PONG_X[i] - 6, py - PONG_PAD / 2, PONG_X[i] + 6, py + PONG_PAD / 2)
                cv.itemconfigure(ui["score"][i], text=str(live["s"][i]))
            wait = live["w"] - (now - live["at"])
            cv.itemconfigure(ui["note"], text=s["result"] or (str(math.ceil(wait)) if wait > 0 and not sum(live["s"]) else ""))
        ui["win"].after(16, self._pong_frame, ui)

    # ------------------------------------------------------------------
    #  Pool
    # ------------------------------------------------------------------
    POOL_COLOURS = ("#F2C200", "#1C5FD0", "#D92B2B", "#6B2FA0", "#F07A1C", "#14804A", "#8C1C2C")
    POOL_EDGE = 34
    POOL_RING = [(math.cos(i * math.pi / 9), math.sin(i * math.pi / 9)) for i in range(18)]

    def _open_pool(self, gid):
        e = self.POOL_EDGE
        ui = self._game_window(gid, "Pool (8-ball)", POOL_W + 2 * e, POOL_H + 2 * e, "#6B4423")
        cv = ui["cv"]
        cv.create_rectangle(e - 15, e - 15, e + POOL_W + 15, e + POOL_H + 15, fill="#17603C", width=0)
        cv.create_rectangle(e, e, e + POOL_W, e + POOL_H, fill="#1F7A4D", width=0)
        cv.create_line(e + POOL_W * 0.25, e, e + POOL_W * 0.25, e + POOL_H, fill="#2F8F5F")
        c, m, half = 28, 26, POOL_W / 2
        for y, up in ((0, -1), (POOL_H, 1)):        # openings of the pockets
            cv.create_polygon(*[v + e for v in (half - m, y, half + m, y, half + m - 5, y + up * 16, half - m + 5, y + up * 16)], fill="#1F7A4D")
            for x, way in ((0, -1), (POOL_W, 1)):
                cv.create_polygon(*[v + e for v in (x - way * c, y, x + way * (c - 14 - c), y + up * 12, x + way * 12, y + up * (c - 14 - c), x, y - up * c)], fill="#1F7A4D")
        for x, y in POOL_POCKETS:
            r = 20 if x != half else 17
            cv.create_oval(e + x - r, e + y - r, e + x + r, e + y + r, fill="#0B0B0B", width=0)
        for x1, y1, x2, y2 in POOL_RAILS:
            cv.create_line(x1 + e, y1 + e, x2 + e, y2 + e, fill="#0F4A2D", width=2)
        # The small white ball: click where the cue should hit it
        ui["spin"] = (0.0, 0.0)
        ball = ui["spin_cv"] = tk.Canvas(ui["top"], width=46, height=46, bg=self.theme["bg"], highlightthickness=0, cursor="crosshair")
        ball.place(relx=1.0, x=-150, y=0, anchor="ne")
        spin_label = ttk.Label(ui["top"], text="Spin", style="Muted.TLabel")
        spin_label.place(relx=1.0, x=-202, y=14, anchor="ne")
        ball.create_oval(2, 2, 44, 44, fill="#FFFFFF", outline="#8A8F9C")
        ball.create_line(23, 6, 23, 40, fill="#D5D8E0")
        ball.create_line(6, 23, 40, 23, fill="#D5D8E0")
        ball.create_oval(0, 0, 0, 0, fill="#E03131", width=0, tags="dot")
        for ev in ("<Button-1>", "<B1-Motion>"):
            ball.bind(ev, lambda ev: self._pool_spin(ui, (ev.x - 23) / 20, (23 - ev.y) / 20))
        ball.bind("<Double-Button-1>", lambda ev: self._pool_spin(ui, 0, 0))
        self._pool_spin(ui, 0, 0)
        ui.update(film=None, aim=None, press=None, white=None, drag=False, power=0.0, pos={}, turned={})
        cv.bind("<Motion>", lambda ev: self._pool_mouse(ui, ev, "move"))
        cv.bind("<Button-1>", lambda ev: self._pool_mouse(ui, ev, "down"))
        cv.bind("<B1-Motion>", lambda ev: self._pool_mouse(ui, ev, "drag"))
        cv.bind("<ButtonRelease-1>", lambda ev: self._pool_mouse(ui, ev, "up"))
        return ui

    def _pool_spin(self, ui, side, top):
        """Remember where the cue hits the white ball: up rolls on, down comes back, left and right bend off the cushions."""
        far = max(1.0, math.hypot(side, top) / 0.85)
        ui["spin"] = side / far, top / far
        x, y = 23 + ui["spin"][0] * 20, 23 - ui["spin"][1] * 20
        ui["spin_cv"].coords("dot", x - 4, y - 4, x + 4, y + 4)

    def _draw_pool(self, ui):
        s = ui["state"]
        film = s.pop("film", None)
        ui.update(aim=None, press=None, white=None, drag=False, power=0.0)
        if film:
            ui["run"] = run = object()
            ui["film"] = True
            first = film["pictures"][0]
            ui["pos"] = {n: (first[2 * k] / 10, first[2 * k + 1] / 10) for k, n in enumerate(film["order"])}
            self._pool_balls(ui)
            self._pool_labels(ui)
            self._pool_film(ui, run, film, time.perf_counter())
        else:
            ui["run"] = ui["film"] = None
            self._pool_still(ui)

    def _pool_still(self, ui):
        ui["pos"] = {int(n): b for n, b in ui["state"]["balls"].items()}
        self._pool_labels(ui)
        self._pool_balls(ui)

    def _pool_film(self, ui, run, film, start):
        if ui.get("run") is not run or not ui["win"].winfo_exists():
            return
        at = (time.perf_counter() - start) * POOL_FILM
        i, part = int(at), at % 1
        if i >= len(film["pictures"]):
            ui["film"] = None
            self._pool_spin(ui, 0, 0)
            self._pool_still(ui)
            return
        now, then = film["pictures"][i], film["pictures"][min(i + 1, len(film["pictures"]) - 1)]
        for k, n in enumerate(film["order"]):
            x, y, x2, y2 = now[2 * k], now[2 * k + 1], then[2 * k], then[2 * k + 1]
            if x == -999:
                if n in ui["pos"]:
                    del ui["pos"][n]
                    ui["cv"].delete(f"ball{n}")
                continue
            if x2 != -999:         # glide between two pictures
                x, y = x + (x2 - x) * part, y + (y2 - y) * part
            old = ui["pos"].get(n)
            if old is None:
                continue
            new = (x / 10, y / 10)
            if abs(new[0] - old[0]) + abs(new[1] - old[1]) > 0.04:
                ui["cv"].move(f"ball{n}", new[0] - old[0], new[1] - old[1])
                self._pool_roll(ui, n, new, new[0] - old[0], new[1] - old[1])
                ui["pos"][n] = new
        ui["win"].after(15, self._pool_film, ui, run, film, start)

    def _pool_roll(self, ui, n, at, dx, dy):
        """Turn a ball as far as it moved, and draw its number and stripe where they are now."""
        if not n:
            return
        cv, r = ui["cv"], POOL_R
        spot, pole = ui["turned"].setdefault(n, ((0.0, 0.0, 1.0), (0.0, 1.0, 0.0)))      # where the number and the end of the ball point
        way = math.hypot(dx, dy)
        if way:
            ux, uy, s, c = dx / way, dy / way, math.sin(way / r), math.cos(way / r)

            def turn(v):
                along = v[0] * ux + v[1] * uy
                new = along * c + v[2] * s
                return v[0] + (new - along) * ux, v[1] + (new - along) * uy, v[2] * c - along * s
            spot, pole = ui["turned"][n] = turn(spot), turn(pole)
        x, y = at[0] + self.POOL_EDGE, at[1] + self.POOL_EDGE
        if n > 8:
            for cap, side in (("a", 1), ("b", -1)):
                px, py, pz = (v * side for v in pole)
                # Two directions along the edge of the cap
                long = math.hypot(px, py)
                qx, qy = (-py / long, px / long) if long > 0.01 else (1.0, 0.0)
                wx, wy, wz = -pz * qy, pz * qx, px * qy - py * qx
                out = []
                for co, si in self.POOL_RING:
                    ex, ey, ez = px * 0.72 + (qx * co + wx * si) * 0.69, py * 0.72 + (qy * co + wy * si) * 0.69, pz * 0.72 + wz * si * 0.69
                    if ez < 0:          # behind the ball: follow its outline
                        size = math.hypot(ex, ey) or 1.0
                        ex, ey = ex / size, ey / size
                    out += (x + ex * (r - 0.5), y + ey * (r - 0.5))
                hidden = pz < -0.69
                cv.coords(f"{cap}{n}", *([x, y] * 3 if hidden else out))
        sx, sy, sz = spot
        if sz < 0:                      # there is a number on the other side too
            sx, sy, sz = -sx, -sy, -sz
        size = 5.0 * (0.45 + 0.55 * sz)
        sx, sy = x + sx * (r - 3), y + sy * (r - 3)
        cv.coords(f"spot{n}", sx - size, sy - size, sx + size, sy + size)
        cv.coords(f"no{n}", sx, sy)
        cv.itemconfigure(f"no{n}", state="normal" if sz > 0.55 else "hidden")

    def _pool_labels(self, ui):
        s = ui["state"]
        if ui["film"]:
            self._game_labels(dict(ui, state=dict(s, result=None)), "...")
            return
        info = s.get("note") or ""
        if s["state"] == "playing":
            group = s["groups"][s["seat"]] if s["seat"] is not None else None
            if group:
                info += f" You have the {group}."
            if s["my_turn"]:
                info += (" Your turn: drag the white ball where you want it, then" if s["hand"] else " Your turn:") + \
                    " aim, hold the button, pull back and let go."
            else:
                info += f" {s['names'][s['turn']]} is playing" + (f" ({s['groups'][s['turn']]})." if s["groups"][s["turn"]] else ".")
        self._game_labels(ui, info.strip())

    def _pool_balls(self, ui):
        cv, e, r, s = ui["cv"], self.POOL_EDGE, POOL_R, ui["state"]
        cv.delete("ball")
        for n, (x, y) in ui["pos"].items():
            if n == 0 and ui["white"]:
                x, y = ui["white"]
            x, y = x + e, y + e
            colour = "#FFFFFF" if n == 0 else "#151515" if n == 8 else self.POOL_COLOURS[(n - 1) % 8]
            tags = ("ball", f"ball{n}")
            cv.create_oval(x - r + 2, y - r + 3, x + r + 3, y + r + 4, fill="#17603C", width=0, tags=tags)       # shadow
            cv.create_oval(x - r, y - r, x + r, y + r, fill=colour, outline="#0E3A25", tags=tags)
            for cap in (("a", "b") if n > 8 else ()):         # a stripe is a coloured ball with two white caps
                cv.create_polygon(0, 0, 0, 0, 0, 0, fill="#FFFFFF", tags=tags + (f"{cap}{n}",))
            if n:
                cv.create_oval(0, 0, 0, 0, fill="#FFFFFF", width=0, tags=tags + (f"spot{n}",))
                cv.create_text(0, 0, text=str(n), font=("", -8, "bold"), fill="#111111", tags=tags + (f"no{n}",))
            cv.create_oval(x - 6, y - 7, x - 2, y - 4, fill="#FFFFFF" if n else "#F1F3F5", width=0, tags=tags)   # shine
            self._pool_roll(ui, n, (x - e, y - e), 0, 0)
        if ui["film"] or not s.get("my_turn") or 0 not in ui["pos"]:
            return
        wx, wy = ui["white"] or ui["pos"][0]
        if s["hand"]:
            cv.create_oval(wx + e - r - 5, wy + e - r - 5, wx + e + r + 5, wy + e + r + 5, outline="#FFFFFF", dash=(4, 3), width=2, tags="ball")
        if ui["aim"] is None or ui["drag"]:
            return
        dx, dy = math.cos(ui["aim"]), math.sin(ui["aim"])
        # Where the white ball first touches something
        reach, target = 2000.0, None
        for n, (x, y) in ui["pos"].items():
            if n:
                along = (x - wx) * dx + (y - wy) * dy
                off = abs((x - wx) * dy - (y - wy) * dx)
                if along > 0 and off < 2 * r and along - math.sqrt(4 * r * r - off * off) < reach:
                    reach, target = along - math.sqrt(4 * r * r - off * off), (x, y)
        for v, d, size in ((wx, dx, POOL_W), (wy, dy, POOL_H)):
            if d and ((size - r if d > 0 else r) - v) / d < reach:
                reach, target = max(0, ((size - r if d > 0 else r) - v) / d), None
        gx, gy = wx + dx * reach + e, wy + dy * reach + e
        cv.create_line(wx + e, wy + e, gx, gy, fill="#DDEEE4", dash=(5, 4), tags="ball")
        cv.create_oval(gx - r, gy - r, gx + r, gy + r, outline="#DDEEE4", tags="ball")
        if target:
            tx, ty = target[0] + e, target[1] + e
            cv.create_line(tx, ty, tx + (tx - gx) * 2.2, ty + (ty - gy) * 2.2, fill="#FFE066", width=2, tags="ball")
        back = r + 6 + ui["power"] * 90
        cv.create_line(wx + e - dx * back, wy + e - dy * back, wx + e - dx * (back + 230), wy + e - dy * (back + 230),
                       fill="#E0B877", width=6, capstyle="round", tags="ball")
        if ui["power"]:
            cv.create_rectangle(e, 8, e + 300, 20, outline="#FFFFFF", tags="ball")
            cv.create_rectangle(e, 8, e + 300 * ui["power"], 20, fill="#FF6B4A" if ui["power"] > 0.7 else "#FFD43B", width=0, tags="ball")

    def _pool_mouse(self, ui, event, what):
        s, e = ui["state"], self.POOL_EDGE
        if not s.get("my_turn") or ui["film"] or 0 not in ui["pos"]:
            return
        x, y = event.x - e, event.y - e
        wx, wy = ui["white"] or ui["pos"][0]
        if what == "down":
            if s["hand"] and math.hypot(x - wx, y - wy) < POOL_R * 1.6:
                ui["drag"] = True
            else:
                ui["aim"], ui["press"] = math.atan2(y - wy, x - wx), (x, y)
        elif what == "drag" and ui["drag"]:
            x, y = min(POOL_W - POOL_R, max(POOL_R, x)), min(POOL_H - POOL_R, max(POOL_R, y))
            if pool_spot(ui["pos"], x, y):
                ui["white"] = (x, y)
        elif what == "drag" and ui["press"]:
            pulled = -((x - ui["press"][0]) * math.cos(ui["aim"]) + (y - ui["press"][1]) * math.sin(ui["aim"]))
            ui["power"] = min(1.0, max(0.0, pulled / 170))
        elif what == "up":
            shoot = ui["press"] and ui["power"] >= 0.03
            if shoot:
                place = " {:.1f} {:.1f}".format(*ui["white"]) if ui["white"] else ""
                if self._send(f"/table_do {ui['gid']} shoot {ui['aim']:.5f} {ui['power']:.3f} {ui['spin'][0]:.3f} {ui['spin'][1]:.3f}{place}"):
                    s["my_turn"] = False         # until the room answers
            ui.update(press=None, drag=False, power=0.0)
        elif what == "move":
            ui["aim"] = math.atan2(y - wy, x - wx)
        self._pool_balls(ui)

    # ------------------------------------------------------------------
    #  Group chats
    # ------------------------------------------------------------------
    def _group(self, do, gid=0, **more):
        return self._send("GC:" + json.dumps(dict(more, do=do, gid=gid)))

    def _on_group(self, kind, d):
        if kind == "groups":
            self.groups = {g["gid"]: g for g in d}
            for gid in [i for i in self.group_logs if i not in self.groups]:
                for m in self.group_logs.pop(gid):
                    self._forget_group_message(m)
                self.group_unread.pop(gid, None)
            if self.group_wanted in self.groups:
                self.group_open, self.group_wanted = self.group_wanted, None
                self.open_groups()
            elif self.group_open not in self.groups:
                self.group_open = next(iter(self.groups), None)
        elif kind == "group_log":
            self.group_logs[d["gid"]] = [m for m in d["log"] if m["uid"] not in self.ignored]
            for m in self.group_logs[d["gid"]]:
                self._keep_group_message(m, d["gid"])
            if d.get("show"):
                self.group_wanted = d["gid"]
        elif kind == "group_msg":
            m = d["m"]
            if m["uid"] in self.ignored:
                return
            log = self.group_logs.setdefault(d["gid"], [])
            log.append(m)
            self._keep_group_message(m, d["gid"])
            while len(log) > 300:
                self._forget_group_message(log.pop(0))
            reading = self.group_open == d["gid"] and self._groups_shown() and self._is_focused()
            if m["user"] and m["uid"] != self.my_uid and not reading:
                self.group_unread[d["gid"]] = self.group_unread.get(d["gid"], 0) + 1
                name = self.groups.get(d["gid"], {}).get("name", "Group chat")
                what = {"file": f"shared {message_label(m)}", "voice": "sent a voice message", "photo": "sent a picture",
                        "game": "started a game of " + TABLE_GAMES[m["table"]["game"]][0] if m.get("table") else ""}.get(m["kind"], m["text"])
                self._notify(f"{m['user']} in {name}", what[:120], important=True)
        elif kind == "group_upd":
            log = self.group_logs.get(d["gid"], [])
            for i, m in enumerate(log):
                if m["id"] == d["m"]["id"]:
                    log[i] = d["m"]
                    self._keep_group_message(d["m"], d["gid"])
        elif kind == "group_del":
            for m in self.group_logs.get(d["gid"], []):
                if m["id"] == d["id"]:
                    self.group_logs[d["gid"]].remove(m)
                    self._forget_group_message(m)
                    break
        elif kind == "group_invite":
            if self._is_ignored_name(d["from"]):
                return
            text = f"{d['from']} invited you to the group chat '{d['name']}'."
            self._add_entry({"line": text}, [(text + "  ", ("alert",)), ("[Join]", ("url", "link", f"act|group|{int(d['gid'])}")), ("\n", ())])
            self._notify(d["from"], f"invited you to the group chat '{d['name']}'", important=True)
            if not self.hidden_by_eject:
                self._ask_group(d)
        self._show_groups()

    def _groups_shown(self):
        return bool(self.groups_win and self.groups_win.winfo_exists())

    def _join_group(self, gid):
        if gid in self.groups:
            self.group_open = gid
            self.open_groups()
        else:
            self._group("join", gid)

    def _ask_group(self, d):
        win = self._popup("Group chat invitation")
        win.resizable(False, False)
        box = ttk.Frame(win, padding=18)
        box.pack()
        ttk.Label(box, text=f"Do you wish to join the group chat '{d['name']}'?", font=("", 11, "bold"), wraplength=340).pack(anchor="w")
        ttk.Label(box, text=f"{d['from']} invited you.", style="Muted.TLabel").pack(anchor="w", pady=(4, 14))
        row = ttk.Frame(box)
        row.pack(anchor="e")

        def answer(do):
            win.destroy()
            if do == "join":
                self._join_group(d["gid"])
            else:
                self._group("no", d["gid"])
        ttk.Button(row, text="No thanks", command=lambda: answer("no")).pack(side="left", padx=6)
        ttk.Button(row, text="Join", style="Accent.TButton", command=lambda: answer("join")).pack(side="left")
        self.root.update_idletasks()
        win.geometry(f"+{self.root.winfo_rootx() + max(0, self.root.winfo_width() // 2 - 190)}+{self.root.winfo_rooty() + 90}")

    def _pick_people(self, title, gid=None):
        """Choose who to invite, and a name when it is a new group chat."""
        win = self._popup(title)
        win.resizable(False, False)
        t = self.theme
        box = ttk.Frame(win, padding=16)
        box.pack()
        entry = None
        if gid is None:
            ttk.Label(box, text="Name of the group chat:").pack(anchor="w")
            entry = ttk.Entry(box, width=34)
            entry.pack(fill="x", pady=(2, 10))
            entry.focus_set()
        inside = set(self.groups[gid]["members"]) if gid else set()
        people = [u for u in self.users if u["uid"] != self.my_uid and u["uid"] not in inside]
        ttk.Label(box, text="Invite (click each name):" if people else "Nobody else is here to invite.").pack(anchor="w")
        lst = tk.Listbox(box, selectmode="multiple", height=min(10, max(3, len(people))), activestyle="none", exportselection=False, relief="flat",
                         highlightthickness=0, bg=t["field"], fg=t["fg"], selectbackground=t["accent"], selectforeground=t["accent_fg"])
        for u in people:
            lst.insert("end", " " + u["name"])
        lst.pack(fill="x", pady=(2, 12))

        def go(_event=None):
            to = [people[i]["uid"] for i in lst.curselection()]
            if gid is None:
                name = entry.get().strip()
                if not name:
                    entry.focus_set()
                    return
                self._group("new", text=name, to=to)
            elif to:
                self._group("invite", gid, to=to)
            win.destroy()
        if entry:
            entry.bind("<Return>", go)
        win.bind("<Escape>", lambda e: win.destroy())
        ttk.Button(box, text="Create" if gid is None else "Invite", style="Accent.TButton", command=go).pack(anchor="e")
        win.ui = {"entry": entry, "list": lst, "go": go}
        return win

    def open_groups(self):
        """The window with all the group chats I am in."""
        if not self.connected or self.hidden_by_eject:
            return
        if self._groups_shown():
            self.groups_win.lift()
            self._show_groups()
            return
        win = self.groups_win = self._popup("Group chats", "860x500")
        win.minsize(660, 320)
        t = self.theme
        left = ttk.Frame(win, padding=(12, 12, 0, 12), width=190)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)
        ttk.Button(left, text="New group chat", style="Accent.TButton", command=lambda: self._pick_people("New group chat")).pack(side="bottom", fill="x", pady=(8, 0))
        lst = tk.Listbox(left, activestyle="none", exportselection=False, relief="flat", highlightthickness=0, bg=t["panel"], fg=t["fg"],
                         selectbackground=t["accent"], selectforeground=t["accent_fg"])
        lst.pack(fill="both", expand=True)
        right = ttk.Frame(win, padding=12)
        right.pack(side="left", fill="both", expand=True)
        top = ttk.Frame(right)
        top.pack(fill="x", pady=(0, 6))
        leave = ttk.Button(top, text="Leave", style="Small.TButton", command=lambda: self.group_open and self._group("leave", self.group_open))
        leave.pack(side="right")
        invite = ttk.Button(top, text="Invite...", style="Small.TButton",
                            command=lambda: self.group_open and self._pick_people("Invite to the group chat", self.group_open))
        invite.pack(side="right", padx=4)
        call = ttk.Button(top, text="📞 Call", style="Small.TButton", command=lambda: self.group_call(self.group_open))
        call.pack(side="right")
        play = ttk.Button(top, text="🎲 Play", style="Small.TButton", command=lambda: self._group_play(play))
        play.pack(side="right", padx=4)
        title = ttk.Label(top, font=("", 11, "bold"))
        title.pack(anchor="w")
        members = ttk.Label(top, style="Muted.TLabel", wraplength=300, justify="left")
        members.pack(anchor="w")
        row = ttk.Frame(right)
        row.pack(side="bottom", fill="x", pady=(8, 0))
        entry = ttk.Entry(row)
        here = lambda: self.group_open if self.group_open in self.groups else None
        icons = {}
        for icon, command in (("clip", lambda: self._group_attach(icons["clip"])), ("smile", lambda: self.open_emoji(entry)),
                              ("camera", lambda: here() and self.open_camera(here())), ("mic", lambda: here() and self.voice_button(here()))):
            icons[icon] = ttk.Button(row, image=self.icons[icon], command=command)
            icons[icon].pack(side="left", padx=(0, 4))

        def send(_event=None):
            text = entry.get().strip()
            if text and self.group_open and self._group("say", self.group_open, text=text[:MAX_MESSAGE_LEN]):
                entry.delete(0, "end")
        entry.bind("<Return>", send)
        ttk.Button(row, text="Send", style="Accent.TButton", command=send).pack(side="right", padx=(6, 0))
        entry.pack(side="left", fill="x", expand=True)
        box = tk.Text(right, state="disabled", wrap="word", width=20, height=5, relief="flat", padx=10, pady=8, bg=t["chat_bg"], fg=t["chat_fg"],
                      font=self.chat_font, highlightthickness=0, spacing3=3)
        box.pack(fill="both", expand=True)
        box.shown = None
        box.bind("<ButtonRelease-1>", self._on_chat_click)
        for ev in ("<Button-3>", "<Button-2>", "<Control-Button-1>"):
            box.bind(ev, lambda e: self._group_menu(e, box))
        box.tag_bind("link", "<Enter>", lambda e: box.configure(cursor="hand2"))
        box.tag_bind("link", "<Leave>", lambda e: box.configure(cursor="arrow"))
        box.configure(cursor="arrow")
        entry.bind("<<Paste>>", lambda e: self._on_paste(e, self.group_open))
        voice_bar = ttk.Frame(right)
        ttk.Button(voice_bar, text="✕", width=3, style="Small.TButton", command=self.cancel_voice).pack(side="right")
        ttk.Button(voice_bar, text="Send voice message", style="Small.TButton", command=self.send_voice).pack(side="right", padx=4)
        ttk.Label(voice_bar, textvariable=self.voice_var, style="Error.TLabel").pack(side="left")

        def closed():
            if self.recorder and self.voice_gc:
                self.cancel_voice()
            win.destroy()
        win.protocol("WM_DELETE_WINDOW", closed)
        win.ui = {"voice_bar": voice_bar, "row": row, "icons": icons, "list": lst, "title": title, "members": members, "entry": entry, "box": box, "buttons": (leave, invite, call, play), "call": call, "play": play, "send": send, "gids": []}

        def pick(_event):
            chosen = lst.curselection()
            if chosen:
                self.group_open = win.ui["gids"][chosen[0]]
                self._show_groups()
                entry.focus_set()
        lst.bind("<<ListboxSelect>>", pick)
        win.bind("<FocusIn>", lambda e: e.widget is win and self._show_groups())
        self._show_groups()
        entry.focus_set()

    def _show_groups(self):
        if self._groups_shown():
            ui = self.groups_win.ui
            gid = self.group_open
            self.group_unread.pop(gid, None)
            ui["gids"] = list(self.groups)
            ui["list"].delete(0, "end")
            for i, (n, g) in enumerate(self.groups.items()):
                new = self.group_unread.get(n)
                ui["list"].insert("end", f" {g['name']}" + (f"  ({new} new)" if new else ""))
                if n == gid:
                    ui["list"].selection_set(i)
            g = self.groups.get(gid)
            names = {u["uid"]: u["name"] for u in self.users}
            ui["title"].configure(text=g["name"] if g else "No group chats yet")
            ui["members"].configure(text=", ".join(names[u] for u in g["members"] if u in names) if g else "Make one and invite people. It is gone when the room closes.")
            for b in ui["buttons"] + tuple(ui["icons"].values()):
                b.state(["!disabled" if g else "disabled"])
            on = self._group_live(gid)
            ui["call"].configure(text="📞 Open call" if on and on is self.live else f"📞 Join call ({len(on['people'])})" if on else "📞 Call",
                                 style="SmallAccent.TButton" if on else "Small.TButton")
            self._fill_group_box(ui["box"], self.group_logs.get(gid, []) if g else [])
        new = sum(self.group_unread.values())
        self.groups_btn.configure(text=f"Group chats ({new} new)" if new else f"Group chats ({len(self.groups)})" if self.groups else "Group chats",
                                  style="SmallAccent.TButton" if new else "Small.TButton")

    # ------------------------------------------------------------------
    #  System chat on or off, and the drawn icons
    # ------------------------------------------------------------------
    def toggle_system_chat(self, on=None):
        self.settings["system_chat"] = not self.settings["system_chat"] if on is None else on
        self.settings.save()
        self._show_system_chat()

    def _show_system_chat(self):
        """Hide or show routine room lines such as 'Bo joined the room', also the ones already on the screen."""
        on = self.settings["system_chat"]
        self.chat_box.tag_configure("routine", elide=not on)
        self.system_btn.configure(text=f"System chat: {'on' if on else 'off'}")
        if self.at_bottom:
            self.chat_box.see("end")

    def _show_icons(self):
        size = max(16, round(18 * self.root.winfo_fpixels("1i") / 96))
        for name, button in self.icon_buttons.items():
            self.icons[name] = tk.PhotoImage(master=self.root, data=base64.b64encode(icon_png(name, size, self.theme["fg"])))
            button.configure(image=self.icons[name])
            if self._groups_shown():
                self.groups_win.ui["icons"][name].configure(image=self.icons[name])

    # ------------------------------------------------------------------
    #  Snake: one board. Others can watch it
    # ------------------------------------------------------------------
    SNAKE_CELL = 22

    def _open_snake(self, gid):
        win = self._table_window(gid, "Snake")
        ui = {"win": win, "gid": gid, "state": {}, "boards": {}, "live": None}
        left = ttk.Frame(win, padding=12)
        left.pack(side="left", anchor="n")
        ui["title"] = ttk.Label(left, font=("", 11, "bold"))
        ui["title"].pack(anchor="w", pady=(0, 6))
        ui["cv"] = tk.Canvas(left, width=SNAKE_W * self.SNAKE_CELL, height=SNAKE_H * self.SNAKE_CELL, bg="#10131A", highlightthickness=0)
        ui["cv"].pack()
        row = ttk.Frame(left)
        row.pack(fill="x", pady=(8, 0))
        ui["go"] = ttk.Button(row, text="Start", style="Accent.TButton", command=lambda: self._send(f"/table_do {gid} go"))
        ui["go"].pack(side="right")
        ui["leave"] = ttk.Button(row, text="Leave", style="Small.TButton", command=lambda: self._leave_snake(ui))
        ui["leave"].pack(side="right", padx=8)
        ui["info"] = ttk.Label(row, style="Muted.TLabel")
        ui["info"].pack(side="left")
        for way, keys in (("up", ("Up", "w", "W")), ("down", ("Down", "s", "S")), ("left", ("Left", "a", "A")), ("right", ("Right", "d", "D"))):
            for key in keys:
                win.bind(f"<KeyPress-{key}>", lambda e, way=way: self._snake_key(ui, way))
        win.bind("<space>", lambda e: self._snake_key(ui, None))
        win.focus_set()
        return ui

    def _leave_snake(self, ui):
        self._send(f"/table_leave {ui['gid']}")
        if not ui["state"].get("playing"):
            self.tables.pop(ui["gid"], None)
            ui["win"].destroy()

    def _snake_key(self, ui, way):
        mine = ui["boards"].get(self.my_uid)
        if not mine:
            return
        if mine["on"] and way:
            self._send(f"/table_do {ui['gid']} turn {way}")
        elif way is None and not mine["on"]:
            self._send(f"/table_do {ui['gid']} go")
        return "break"

    def _draw_snake(self, ui):
        ui["boards"] = {b["u"]: b for b in ui["state"]["boards"]}
        for uid in ui["boards"]:
            self._paint_snake(ui, uid)
        if not ui["boards"]:         # the player left while somebody was watching
            ui["info"].configure(text="The game is over.")

    def _on_snake(self, d):
        ui = self.tables.get(d["gid"])
        if ui and d["u"] in ui["boards"]:
            ui["boards"][d["u"]].update(d)
            for b in ui["state"]["boards"]:
                if b["u"] == d["u"]:
                    b.update(d)
            self._paint_snake(ui, d["u"])

    def _paint_snake(self, ui, uid):
        b, size, cv = ui["boards"][uid], self.SNAKE_CELL, ui["cv"]
        cv.delete("all")
        if b["food"] >= 0:
            y, x = divmod(b["food"], SNAKE_W)
            cv.create_oval(x * size + 1, y * size + 1, (x + 1) * size - 1, (y + 1) * size - 1, fill="#FF4D4D", width=0)
        for i, c in enumerate(b["cells"]):
            y, x = divmod(c, SNAKE_W)
            cv.create_rectangle(x * size + 1, y * size + 1, (x + 1) * size - 1, (y + 1) * size - 1, fill="#FFFFFF" if i == 0 else "#4CD07D", width=0)
        ui["title"].configure(text=f"{b['name']}: {len(b['cells'])} long, best {b['best']}")
        mine = uid == self.my_uid
        started = b["best"] > 0
        if not b["on"]:
            text = ("Game over" if started else "Snake") + ("\nPress Space or Start" if mine else "")
            cv.create_text(SNAKE_W * size / 2, SNAKE_H * size / 2, text=text, justify="center", fill="#FFFFFF", font=("", 20, "bold"))
        ui["go"].configure(text="Play again" if started else "Start")
        ui["go"].state(["!disabled" if mine and not b["on"] else "disabled"])
        ui["info"].configure(text="Steer with the arrow keys or W A S D." if mine else "You are watching.")

    # ------------------------------------------------------------------
    #  Group chats: the message list and everything that can be sent there
    # ------------------------------------------------------------------
    def _message_of(self, mid):
        return self.messages.get(mid) or self.group_msgs.get(mid)

    def _group_name(self, gc):
        return f"the group chat '{self.groups[gc]['name']}'" if gc in self.groups else "everyone in the room"

    def _keep_group_message(self, m, gid):
        if m["kind"] == "sys":
            return
        m["gc"] = gid
        self.group_msgs[m["id"]] = m
        if m["kind"] == "photo":
            self._want_photo(m["id"])

    def _forget_group_message(self, m):
        mid = m.get("id")
        if self.group_msgs.pop(mid, None):
            for store in (self.thumbs, self.photo_data, self.photo_errors):
                store.pop(mid, None)

    def _fill_group_box(self, box, log):
        at_bottom, top = box.yview()[1] > 0.99, box.yview()[0]
        # The same colours and fonts as the main chat
        for tag in self.chat_box.tag_names():
            if tag != "sel" and not tag.startswith(("e|", "act|")):
                for opt in ("foreground", "background", "font", "underline", "lmargin1", "lmargin2"):
                    box.tag_configure(tag, **{opt: self.chat_box.tag_cget(tag, opt)})
        box.configure(state="normal")
        box.delete("1.0", "end")
        for tag in box.tag_names():
            if tag.startswith(("act|", "m|")):
                box.tag_delete(tag)
        for m in log:
            begin = box.index("end-1c")
            for what, tags in [(m["text"] + "\n", ("muted",))] if m["kind"] == "sys" else self._message_pieces(m):
                if isinstance(what, str):
                    box.insert("end", what, tags)
                else:
                    start = box.index("end-1c")
                    box.image_create("end", image=what, padx=4, pady=4)
                    for tag in tags:
                        box.tag_add(tag, start)
            box.tag_add(f"m|{m['id']}", begin, "end-1c")
        box.configure(state="disabled")
        if at_bottom or box.shown != self.group_open:
            box.see("end")
        else:
            box.yview_moveto(top)
        box.shown = self.group_open

    def _group_menu(self, event, box):
        """Right-click in a group chat."""
        menu = self._menu()
        if box.tag_ranges("sel"):
            menu.add_command(label="Copy selected text", command=lambda: self._copy(box.get("sel.first", "sel.last")))
        line = int(box.index(f"@{event.x},{event.y}").split(".")[0])
        text = box.get(f"{line}.0", f"{line}.end").strip()
        if text:
            menu.add_command(label="Copy line", command=lambda: self._copy(text))
        mid = next((int(t[2:]) for t in box.tag_names(f"@{event.x},{event.y}") if t.startswith("m|")), 0)
        gid, m = self.group_open, self.group_msgs.get(mid)
        if m and gid in self.groups and (m["uid"] == self.my_uid or self.groups[gid].get("owner") == self.my_uid or self._can("moderate")):
            menu.add_command(label="Delete", command=lambda: self._group("del", gid, id=mid))
        if menu.index("end") is not None:
            menu.tk_popup(event.x_root, event.y_root)
        return "break"

    def _group_play(self, button):
        """Start a game that belongs to this group chat."""
        gc = self.group_open
        if gc not in self.groups:
            return
        menu = self._menu()
        if self._can("games"):
            for game, (title, _seats) in TABLE_GAMES.items():
                menu.add_command(label=title, command=lambda g=game: self._group("game", gc, game=g))
        else:
            menu.add_command(label="The host has not allowed you to start games")
        menu.tk_popup(button.winfo_rootx(), button.winfo_rooty() + button.winfo_height())

    def _group_attach(self, button):
        gc = self.group_open
        if gc not in self.groups:
            return
        menu = self._menu()
        menu.add_command(label="Share files...", command=lambda: self.share_files(gc))
        menu.add_command(label="Share a folder...", command=lambda: self.share_folder(gc))
        menu.add_command(label="Send a picture...", command=lambda: self.send_picture_file(gc))
        menu.add_command(label="Take a screenshot...", command=lambda: self.take_screenshot(gc))
        menu.tk_popup(button.winfo_rootx(), button.winfo_rooty() - 90)

    def _show_voice_bar(self):
        """The recording bar goes where the message is going: the room, or the group chat window."""
        if self.voice_gc and self._groups_shown():
            bar, row = self.groups_win.ui["voice_bar"], self.groups_win.ui["row"]
            bar.pack(side="bottom", fill="x", pady=(6, 0), after=row)
        else:
            self.voice_bar.pack(fill="x", before=self.entry_frame, pady=(0, 4))
            self._show_bars()

    def _hide_voice_bar(self):
        self.voice_bar.pack_forget()
        self._show_bars()
        if self._groups_shown():
            self.groups_win.ui["voice_bar"].pack_forget()

    # ------------------------------------------------------------------
    #  Lives for the room, and calls in private and group chats
    # ------------------------------------------------------------------
    def _live(self, do, **more):
        return self._send("LIVE:" + json.dumps(dict(more, do=do)))

    def _live_me(self):
        """My own line in the live, or None when I'm not in it."""
        if self.live and self.live_in:
            return next((p for p in self.live["people"] if p["uid"] == self.my_uid), None)
        return None

    def _live_boss(self):
        """Whether I say yes or no to requests: in a live, whoever started it and the operators. Never in a call."""
        me = self._live_me()
        return bool(me) and self.live["kind"] == "room" and (me["op"] or self.live["host"] == self.my_uid)

    @staticmethod
    def _live_name(g):
        return g.get("title") or f"{g['name']}'s live"

    def _live_title(self, g):
        if g["kind"] == "room":
            return f"🔴 {g['title']}   ({g['name']} is live)" if g.get("title") else f"🔴 {g['name']} is live"
        if g["kind"] == "group":
            return f"📞 Call in {self.groups[g['gid']]['name']}" if g["gid"] in self.groups else "📞 Group call"
        return "📞 Call with " + next((p["name"] for p in g["pair"] if p["uid"] != self.my_uid), "...")

    def _group_live(self, gid):
        return next((g for g in self.lives.values() if g["kind"] == "group" and g["gid"] == gid), None)

    def start_live(self):
        """/live: open the one I am in, start one, or join one when I may not start any."""
        if not self.connected or self.hidden_by_eject:
            return
        if self._live_me():
            self.open_live()
        elif self._can("live"):
            self.new_live()
        elif any(g["kind"] == "room" for g in self.lives.values()):
            self.join_live()
        else:
            self._note("The host has not allowed you to start a live")

    def new_live(self):
        """Create Live: give it a name and start."""
        if not self.connected or self.hidden_by_eject:
            return
        win = self._popup("Create Live")
        win.resizable(False, False)
        box = ttk.Frame(win, padding=18)
        box.pack()
        ttk.Label(box, text="Name of your live", font=("", 11, "bold")).pack(anchor="w")
        name = ttk.Entry(box, width=42)
        name.insert(0, f"{self.my_username}'s live"[:40])
        name.pack(fill="x", pady=(6, 10))
        text = "Everyone in the room can join. Your microphone and camera stay off until you turn them on. " \
               "The others have to ask you or an operator before they can talk or show their camera."
        if self._live_me():
            mine = self.live["kind"] == "room" and self.live["host"] == self.my_uid
            text += f"\n\nYou can only be in one at a time, so {'your live ' + self._live_name(self.live) + ' ends' if mine else 'you leave the one you are in'}."
        ttk.Label(box, text=text, style="Muted.TLabel", wraplength=340, justify="left").pack(anchor="w")
        row = ttk.Frame(box)
        row.pack(fill="x", pady=(14, 0))

        def create(_event=None):
            title = name.get().strip()[:40]
            win.destroy()
            self._enter_live("start", kind="room", title=title)
        ttk.Button(row, text="Create Live", style="Accent.TButton", command=create).pack(side="right")
        ttk.Button(row, text="Cancel", command=win.destroy).pack(side="right", padx=6)
        name.bind("<Return>", create)
        win.bind("<Escape>", lambda e: win.destroy())
        win.ui = {"name": name, "create": create}
        name.focus_set()
        name.selection_range(0, "end")

    # ------------------------------------------------------------------
    #  Host Console: every live in the room, and how much the host allows
    # ------------------------------------------------------------------
    def open_console(self):
        if not (self.is_host and self.room_server and self.connected) or self.hidden_by_eject:
            return
        if self.console_win and self.console_win.winfo_exists():
            self.console_win.lift()
            return
        win = self.console_win = self._popup("Host Console", "680x700")
        win.minsize(620, 600)
        t = self.theme
        facts = ttk.Label(win, font=("", 11, "bold"), padding=(16, 14, 16, 8), justify="left")
        facts.pack(anchor="w")
        load = ttk.Label(win, padding=(16, 0, 16, 10), justify="left")
        load.pack(anchor="w")
        bottom = ttk.Frame(win, padding=(16, 8, 16, 14))
        bottom.pack(side="bottom", fill="x")
        ttk.Label(bottom, text="Allow in this room", font=("", 10, "bold")).pack(anchor="w")
        mode = tk.StringVar(win, self.room_server.live_mode)
        for key, label in LIVE_MODES.items():
            ttk.Radiobutton(bottom, text=label, value=key, variable=mode, command=lambda k=key: self._send(f"/lives {k}")).pack(anchor="w", pady=1)
        ttk.Label(bottom, text="This also counts for private and group calls.", style="Muted.TLabel").pack(side="left", pady=(4, 0))

        def end_all():
            if messagebox.askyesno("End all", "End every live and call in the room now?", parent=win):
                self._send("/lives end")
        stop = ttk.Button(bottom, text="End all now", style="Accent.TButton", command=end_all)
        stop.pack(side="right")
        box = tk.Text(win, state="disabled", wrap="word", relief="flat", padx=14, pady=8, bg=t["chat_bg"], fg=t["chat_fg"], cursor="arrow",
                      font=self.chat_font, highlightthickness=0, spacing1=3, spacing3=3, height=5, width=20)
        limits = ttk.Frame(win, padding=(16, 10, 16, 0))
        limits.pack(side="bottom", fill="x")
        ttk.Label(limits, text="Limits for this computer", font=("", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w")
        names, picks = {0: "No limit", **{n: f"{n} MB a second" for n in (1, 2, 5, 10, 20)}}, {}

        def limit(key):
            self.settings[key] = next(n for n, label in names.items() if label == picks[key].get())
            self.settings.save()
            self._apply_limits()
        for i, (key, label) in enumerate((("live_limit", "Video sent out for lives and calls (sound always goes through)"),
                                          ("file_limit", "Files, sending and receiving")), 1):
            ttk.Label(limits, text=label).grid(row=i, column=0, sticky="w", padx=(0, 12), pady=2)
            c = picks[key] = ttk.Combobox(limits, state="readonly", width=16, values=list(names.values()))
            c.set(names.get(self.settings[key], "No limit"))
            c.grid(row=i, column=1, pady=2)
            c.bind("<<ComboboxSelected>>", lambda e, k=key: limit(k))
        helps = tk.BooleanVar(win, self.settings["host_helps"])

        def help_out():
            self.settings["host_helps"] = helps.get()
            self.settings.save()
            self._apply_limits()
        ttk.Checkbutton(limits, text="Step in for other people's lives and calls when a firewall blocks their computer", variable=helps, command=help_out
                        ).grid(row=3, column=0, columnspan=2, sticky="w", pady=(2, 0))
        bar = ttk.Scrollbar(win, command=box.yview)
        bar.pack(side="right", fill="y", padx=(0, 16))
        box.configure(yscrollcommand=bar.set)
        box.pack(fill="both", expand=True, padx=(16, 0))
        box.tag_configure("name", font=("", 10, "bold"))
        box.tag_configure("off", foreground=t["muted"])
        win.ui = {"facts": facts, "load": load, "picks": picks, "limit": limit, "helps": helps, "help_out": help_out, "box": box, "mode": mode, "stop": stop, "end_all": end_all, "shown": None, "rows": {}}
        self._console_tick(win)

    def _apply_limits(self):
        """The limits of the Host Console only count while this computer is the host."""
        for kind in ("live", "file"):
            TRAFFIC.limits[kind] = self.settings[kind + "_limit"] * 1024 * 1024 if self.is_host else 0
        if self.room_server:
            self.room_server.helps = self.settings["host_helps"]

    def _shut_down(self, lid, title):
        if messagebox.askyesno("Shutdown", f"Shut down '{title}' for everyone in it?", parent=self.console_win):
            self._send(f"/lives shutdown {lid}")

    def _console_tick(self, win):
        if win is not self.console_win or not win.winfo_exists() or not self.room_server:
            return
        server, ui = self.room_server, win.ui
        with server.lock:
            names = {c["uid"]: c["username"] for c in server.clients.values()}
            lives = []
            for g in server.lives.values():
                if g["kind"] == "room":
                    title = f"Live {g['id']}:  " + (g["title"] or f"{g['name']}'s live")
                    where = "this computer" if g["bridge"] == self.my_uid else f"{names.get(g['bridge'], '?')}'s computer"
                    about = (f"Started by {names.get(g['host'], g['name'])}. {len(g['people'])} here, {len(g['cams'])} camera{'' if len(g['cams']) == 1 else 's'} on. "
                             f"Runs through {where}.")
                else:                   # who is in a call is private, and whose computer carries it would give that away
                    title, about = f"Call {g['id']}", "Private or group call."
                lives.append((g["id"], title, about, g["voice"]))
            loads = {g["id"]: g["load"] for g in server.lives.values()}
            calls = sum(g["kind"] != "room" for g in server.lives.values())
            mine = sum(g["bridge"] == self.my_uid for g in server.lives.values())
            mode = server.live_mode
        ui["mode"].set(mode)
        speed = TRAFFIC.speeds()
        show = lambda n: f"{human_size(n)}/s"
        ui["load"].configure(text=f"In:  {show(sum(speed[k, False] for k in TRAFFIC.KINDS))}      Out:  {show(sum(speed[k, True] for k in TRAFFIC.KINDS))}\n" + "\n".join(
            f"{label}:  {show(speed[k, False])} in, {show(speed[k, True])} out" for k, label in TRAFFIC.KINDS.items()))
        shown = (lives, mine, mode)
        if shown != ui["shown"]:
            ui["shown"] = shown
            ui["facts"].configure(text=f"Lives: {len(lives) - calls}      Calls: {calls}      Running through this computer: {mine}")
            ui["stop"].state(["!disabled" if lives else "disabled"])
            box, top = ui["box"], ui["box"].yview()[0]
            box.configure(state="normal")
            box.delete("1.0", "end")
            for row in ui["rows"].values():
                for part in row.values():
                    part.destroy()
            ui["rows"] = {}
            for lid, title, about, voice in lives:
                optimise = ttk.Button(box, text="Allow video" if voice else "Optimise", style="Small.TButton",
                                      command=lambda i=lid, v=voice: self._send(f"/lives {'video' if v else 'optimise'} {i}"))
                optimise.state(["!disabled" if mode == "normal" else "disabled"])
                end = ttk.Button(box, text="Shutdown", style="Small.TButton", command=lambda i=lid, n=title: self._shut_down(i, n))
                load = tk.Label(box, bg=box["bg"], fg=box["fg"], font=self.chat_font, anchor="w", padx=0, pady=0)
                ui["rows"][lid] = {"optimise": optimise, "shutdown": end, "load": load}
                box.insert("end", title + "    ", "name")
                box.window_create("end", window=optimise)
                box.insert("end", "  ")
                box.window_create("end", window=end)
                box.insert("end", "\n" + about + (" Voice only." if voice or mode == "voice" else "") + "\n", "off")
                box.window_create("end", window=load)
                box.insert("end", "\n\n")
            if not lives:
                box.insert("end", "No lives or calls right now.\n", "off")
            box.configure(state="disabled")
            box.yview_moveto(top)
        for lid, row in ui["rows"].items():
            load = loads.get(lid)
            row["load"].configure(text=f"Traffic:  {show(load[0])} in, {show(load[1])} out" if load else "Traffic:  no figures yet")
        win.after(700, self._console_tick, win)

    def _enter_live(self, do, **more):
        """Start or join. Whatever I was in before stops first."""
        if not self.connected or self.hidden_by_eject:
            return
        self._stop_ring()
        self.live_not = self.live["id"] if self.live else None
        self._live_off()
        self.live, self.live_in = None, True
        self._live(do, **more)

    def call(self, name):
        """Call one person, from a private chat."""
        u = next((u for u in self.users if u["name"].lower() == name.strip().lstrip("@").lower()), None)
        if not u or u["uid"] == self.my_uid:
            self._note("Usage: /call <another user who is online>")
            return
        if not self._can("calls"):
            self._note("The host has not allowed you to call people")
            return
        g = self.live
        if g and g["kind"] == "pair" and any(p["uid"] == u["uid"] for p in g["pair"]):
            self.open_live()
            return
        self._enter_live("start", kind="pair", uid=u["uid"])

    def group_call(self, gid):
        g = self._group_live(gid)
        if g and g is self.live:
            self.open_live()
        elif g:
            self.join_live(g["id"])
        elif gid in self.groups:
            if self._can("calls"):
                self._enter_live("start", kind="group", gid=gid)
            else:
                self._note("The host has not allowed you to call people")

    def join_live(self, lid=None):
        g = self.lives.get(lid) if lid else next((g for g in self.lives.values() if g["kind"] == "room"), None)
        if not g:
            self._note("That live or call is over" if lid else "There is no live right now")
        elif self.live and g["id"] == self.live["id"]:
            self.open_live()
        else:
            self._enter_live("join", id=g["id"])

    def leave_live(self):
        self._live("leave")
        self._live_off()
        self.live = None

    # Somebody calls me
    def _ring(self, g):
        if self.hidden_by_eject or g["host"] in self.ignored:
            return
        self._stop_ring()
        win = self.ring_win = self._popup("Call")
        win.lid = g["id"]
        win.resizable(False, False)
        box = ttk.Frame(win, padding=22)
        box.pack()
        ttk.Label(box, text=f"📞 {g['name']} is calling you", font=("", 14, "bold")).pack(pady=(0, 16))
        row = ttk.Frame(box)
        row.pack()

        def answer():
            self.join_live(g["id"])

        def decline():
            self._live("decline", id=g["id"])
            self._stop_ring()
        ttk.Button(row, text="Answer", style="Accent.TButton", command=answer).pack(side="left", padx=8)
        ttk.Button(row, text="Decline", command=decline).pack(side="left")
        win.ui = {"answer": answer, "decline": decline}
        win.protocol("WM_DELETE_WINDOW", decline)
        win.attributes("-topmost", True)
        win.update_idletasks()
        w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        win.geometry(f"+{win.winfo_screenwidth() - w - 30}+{max(0, win.winfo_screenheight() - h - 120)}")
        self._flash_taskbar()
        self._ring_again(win)

    def _ring_again(self, win):
        if win is not self.ring_win or not win.winfo_exists():
            return
        if self.settings["sound"]:
            try:
                if self._live_me() or self.recorder:
                    self.root.bell()                # don't play over a conversation
                else:
                    self.ring_file = self.ring_file or ring_sound()
                    Player.play(self.ring_file)
            except (OSError, RuntimeError, tk.TclError, wave.Error):
                pass
        win.after(2600, self._ring_again, win)

    def _stop_ring(self):
        win, self.ring_win = self.ring_win, None
        if win:
            Player.stop()
            if win.winfo_exists():
                win.destroy()

    def _on_call_end(self, d):
        """A line in the private chat about the call."""
        secs = d["secs"]
        mine, name = d["mine"], d["name"]
        text = {"missed": f"📞 {name} did not answer" if mine else f"📞 Missed call from {name}",
                "declined": f"📞 {name} can't talk now" if mine else f"📞 You declined a call from {name}"}.get(
                    d["why"], f"📞 The call is over ({secs // 60}:{secs % 60:02d})")
        if self._is_ignored_name(name):
            return
        self.dms.setdefault(name.lower(), []).append((None, time.strftime("%H:%M:%S"), text))
        self._refresh_dm(name.lower())
        ui = self.dm_windows.get(name.lower())
        if d["why"] != "over" and not (ui and ui["win"].winfo_exists()):
            self._note(text)
        if d["why"] == "missed" and not mine:
            self._notify(name, "called you", important=True)

    def _live_off(self):
        """Microphone and sound off, window away. Works at once, whatever the room says."""
        self.live_in = self.live_talk = self.live_show = False
        self.live_run = None
        self._talk_stop()
        self._live_mic_off()
        self._live_cam_off(False)
        self._media_off()
        video, self.live_video = self.live_video, None
        if video:
            video.stop()
        out, self.live_out = self.live_out, None
        if out:
            out.stop()
        if self.live_win and self.live_win.winfo_exists():
            self.live_win.destroy()
        self.live_win = None
        self.live_bar.pack_forget()
        self.top_bars.configure(height=1)

    def _live_speaker_on(self):
        old, self.live_out = self.live_out, None
        if old:
            old.stop()
        self.live_out_error = ""
        try:
            self.live_out = LiveSpeaker()
        except OSError as e:
            self.live_out_error = str(e)
            self._note(f"You can't hear the others: {e}")
            self._offer_sound()

    def _offer_sound(self):
        """On Linux the sound software may be missing. The Add-ons page has it."""
        if sys.platform.startswith("linux") and not linux_sound_ready():
            self.open_addons()

    def _live_test_sound(self):
        """Two beeps through the same way as everybody's voice."""
        if not self._live_me():
            return
        if self.live_out is None or self.live_out.error:
            self._live_speaker_on()
        if self.live_out:
            beep = [int(9000 * math.sin(i * f)) for f in (0.2, 0.3) for i in range(VOICE_RATE // 5)]
            self.live_out.feed(-1, array.array("h", beep))
            self.live_tested = time.time()
        self._show_live()

    def _live_mic_off(self):
        mic, self.live_mic = self.live_mic, None
        if mic:
            mic.cancel()
            self.last_mic = (self.settings["microphone"], mic)

    def _live_mic_on(self):
        me = self._live_me()
        if self.live_mic or not me or not me["talk"] or self.hidden_by_eject or self._push_mode() and not self.talk_down:
            return                 # with push to talk it is only on while the key is held
        if not self.settings["microphone"]:
            self.open_microphones(then=self._live_mic_on)
            return
        name, before = self.last_mic or ("", None)
        if before:
            before.thread.join(1)           # some microphones can't be opened twice
        try:
            mic = LiveMic(self._find_microphone(), self._live_say, self.settings["no_hum"])
        except LookupError as e:
            self._note(f"Your microphone '{e.args[0]}' is not connected. Pick another one")
            self.open_microphones(then=self._live_mic_on)
            return
        except OSError as e:
            self._note(f"The microphone did not turn on: {e}")
            self._offer_sound()
            return
        if before and name == self.settings["microphone"]:         # it knows this room already: how loud, and which hums
            mic.gain, mic.loud, mic.noise = before.gain, before.loud, before.noise
            if mic.filter and before.filter:
                mic.filter = before.filter
        self.live_mic = mic
        self.live_mic_since = time.time()
        self._show_live()

    def _live_hum(self, off):
        """The switch 'Remove steady hums'. Works at once, also in the middle of a sentence."""
        self.settings["no_hum"] = off
        self.settings.save()
        if self.live_mic:
            self.live_mic.filter = NoiseFilter() if off else None

    def _live_say(self, data):
        """Runs in the microphone's own thread, so a busy window doesn't interrupt the sound."""
        media = self.media
        if media and self.live_mic and (self.talk_down or not self._push_mode()):
            media.send("a", data)

    # Push to talk
    @staticmethod
    def _key_id(event):
        """One name for a key, the same as pynput gives it."""
        name = event.keysym
        if name in TALK_KEYS:
            return TALK_KEYS[name]
        if len(event.char) == 1 and event.char.isprintable():
            return event.char.lower()
        return name.lower()

    @staticmethod
    def _key_label(key):
        return {"ctrl_l": "Left Ctrl", "ctrl_r": "Right Ctrl", "alt_gr": "AltGr"}.get(key, key.replace("_", " ").title())

    def _push_mode(self):
        return self.settings["talk_mode"] == "push"

    def _talk_key_event(self, event, down):
        """A key in one of LAN-Link's own windows."""
        code = getattr(event, "keycode", 0)
        # A key that is let go can have another name than when it was pressed: "semicolon" instead of ";", so the number counts too
        same = self._key_id(event) == self.settings["talk_key"] or not down and self.talk_down and code and code == self.talk_code
        if not self.live_in or not self._push_mode() or not same:
            return
        if not down:
            self._talk_release()
        elif self.talk_down or not self._typing_now(event.widget):
            self._talk_press(code)

    def _typing_now(self, widget):
        """Keys that write something don't count while somebody is typing."""
        key = self.settings["talk_key"]
        if re.fullmatch(r"f\d+", key) or key in ("ctrl_l", "ctrl_r", "pause", "scroll_lock", "print_screen", "menu"):
            return False
        try:
            return widget.winfo_class() in ("Entry", "TEntry", "Text", "Spinbox", "TSpinbox", "TCombobox") and str(widget.cget("state")) != "disabled"
        except (AttributeError, tk.TclError):
            return False

    def _talk_press(self, code=0):
        me = self._live_me()
        if self.talk_timer:          # Linux reports a held key as many short presses
            self.root.after_cancel(self.talk_timer)
            self.talk_timer = None
        if self.talk_down or not me or not me["talk"]:
            return
        self.talk_down, self.talk_code = True, code
        if not self.live_mic:
            self._live_mic_on()
        self._show_live()
        self._talk_check()

    def _talk_key_is_up(self):
        """Windows can tell at any moment whether a key is held. The message that it was let go can get lost."""
        return os.name == "nt" and self.talk_code and not ctypes.windll.user32.GetAsyncKeyState(self.talk_code) & 0x8000

    def _talk_check(self):
        if self.talk_down:
            if self._talk_key_is_up():
                self._talk_release()
            self.talk_watch = self.root.after(60, self._talk_check)

    def _talk_release(self):
        """A moment later, so the end of the last word isn't cut off."""
        if self.talk_down and not self.talk_timer:
            self.talk_timer = self.root.after(200, self._talk_stop)

    def _talk_stop(self):
        for job in (self.talk_timer, self.talk_watch):
            if job:
                self.root.after_cancel(job)
        self.talk_timer = self.talk_watch = None
        self.talk_down = False
        if self._push_mode():
            self._live_mic_off()
        self._show_live()

    def _talk_focus_lost(self):
        """When nobody can tell us that the key was let go in another window, leaving LAN-Link counts as letting go."""
        if not self.talk_down or self._is_focused() or os.name == "nt" and self.talk_code:
            return
        listens = self.global_listener and self.global_listener.is_alive() and not os.environ.get("WAYLAND_DISPLAY")     # Wayland hides other windows' keys
        if not listens:
            self._talk_stop()

    def _is_talk_key(self, key):
        """For the system-wide listener. Runs on its thread."""
        if not self.live_in or not self._push_mode():
            return False
        name = (getattr(key, "char", None) or getattr(key, "name", None) or "").lower()
        return {"ctrl": "ctrl_l", "shift": "shift_l", "alt": "alt_l", "alt_r": "alt_gr"}.get(name, name) == self.settings["talk_key"]

    def _live_mic_button(self):
        """The one button for my own voice. What it does depends on whether I may talk."""
        me = self._live_me()
        if not me:
            return
        if self.live_mic:
            self._live_mic_off()
            self._show_live()
        elif me["talk"] and self._push_mode():
            return                         # the key does it
        elif me["talk"]:
            self._live_mic_on()
        elif self._live_boss():
            self.live_talk = True          # they pressed it themselves, so the microphone may turn on
            self._live("allow", uid=self.my_uid, what="mic")
        else:
            self._live("ask", what="mic")

    def _on_lives(self, found):
        """Everything that is on, again after each change."""
        old, self.lives = self.lives, {g["id"]: g for g in found}
        for lid, g in self.lives.items():
            if lid in old or g["host"] in (self.my_uid, *self.ignored) or any(p["uid"] == self.my_uid for p in g["people"]):
                continue
            if g["kind"] == "pair":
                if g["ringing"]:
                    self._ring(g)
                continue
            if g["kind"] == "room":
                short = f"is live: {g['title']}" if g.get("title") else "is speaking live"
                text = f"🔴 {g['name']} {short}. Want to join?"
            else:
                where = self.groups[g["gid"]]["name"] if g["gid"] in self.groups else "a group chat"
                text, short = f"📞 {g['name']} started a call in {where}.", f"started a call in {where}"
            self._add_entry({"line": text}, [(text + "  ", ("alert",)), ("[Join]", ("url", "link", f"act|live|{lid}")), ("\n", ())])
            self._notify(g["name"], short, important=g["kind"] == "group")
        if self.ring_win and not self.lives.get(self.ring_win.lid, {}).get("ringing"):
            self._stop_ring()
        mine = next((g for g in self.lives.values() if any(p["uid"] == self.my_uid for p in g["people"])), None)
        if not self.live_in or mine and mine["id"] == self.live_not:
            mine = None                     # I am on my way out of that one
        self._on_live(mine)
        if self._groups_shown() and any(g["kind"] == "group" for g in [*old.values(), *self.lives.values()]):
            self._show_groups()

    def _on_live(self, d):
        """The live or call I am in, or None."""
        old, was = self.live, self._live_me()
        if was and d and old["id"] != d["id"]:
            self._live_off()
            self.live_in, was = True, None
        self.live = d
        me = self._live_me()
        if not me:
            if was:
                self._live_off()
                if old["host"] != self.my_uid and old["kind"] == "room":
                    self._note(f"The live '{old['title']}' has ended" if old.get("title") else f"{old['name']}'s live has ended")
            return
        call = d["kind"] != "room"
        self._media_to(d)
        if self.live_out is None and not was and not self.hidden_by_eject:
            self._live_speaker_on()
        where = "call" if call else "live"
        if not me["talk"]:
            self.live_talk = False
            if self.live_mic:
                self._live_mic_off()
                self._note(f"You were muted in the {where}")
        elif was and not was["talk"]:
            if self.live_talk:
                self.live_talk = False
                self._live_mic_on()
            else:                          # never turn on somebody's microphone without them
                self._allowed(f"You can talk in the {where} now. " + (f"Hold {self._key_label(self.settings['talk_key'])} to talk" if self._push_mode() else
                              "Press 'Turn on my microphone' in the live window"))
        if self.live_cam and not me["show"]:
            self._live_cam_off()
            self._note("Your camera was turned off")
        elif was and me["show"] and not was["show"] and not old.get("voice_only"):
            if self.live_show:
                self.live_show = False
                self._live_cam_on()
            else:
                self._allowed(f"You can show your camera in the {where} now. Press 'Turn on my camera' in the live window")
        if was and self._live_boss():
            for p in d["people"]:
                before = next((q for q in old["people"] if q["uid"] == p["uid"]), {})
                for hand, what in (("hand", "asks to talk"), ("cam_hand", "asks to show their camera")):
                    if p[hand] and not before.get(hand):
                        self._notify(p["name"], f"{what} in the live", important=True)
        if not was:
            self.open_live()
            self.live_run = object()
            self._live_tick(self.live_run)
            self._video_tick(self.live_run)
        self._show_live()

    def _allowed(self, text):
        self._note(text)
        self._notify("Live", text, important=True)
        self.open_live()

    # The way to the computer everything runs through
    def _media_to(self, g):
        """Connect to the bridge, and again to another one when the room says so."""
        way = g.get("via")
        if (way or {}).get("key") == (self.media_way or {}).get("key") or self.hidden_by_eject:
            return
        self._media_off()
        self.media_way = way
        if not way:
            return
        if way["uid"] == self.my_uid:
            self.media = HubEnd(self.hub, g["id"], self.my_uid, self._media_got)
        else:
            self.media = MediaEnd(way, self._media_got, lambda epoch: self.event_queue.put(("unreachable", epoch)))
        if self.live_video:
            self.live_video.media = self.media

    def _media_off(self):
        media, self.media, self.media_way = self.media, None, None
        if media:
            media.stop()

    def _media_got(self, kind, uid, data):
        """A piece of sound or video from somebody. Runs on a thread of the connection."""
        video, out = self.live_video, self.live_out
        if kind == "v":
            if video:
                video.feed(uid, data)
        elif len(data) <= 4000:
            samples = ulaw_decode(data)
            self.live_mics[uid] = time.time()          # their microphone is on
            if max(samples[::4], default=0) > 1500:
                self.live_heard[uid] = time.time()
            if out and uid not in self.ignored:
                out.feed(uid, samples)

    def _on_firewall(self, word):
        """The others can't get through to this computer."""
        self._note(f"The others can't reach your computer for this {word}. To fix it for next time: " + (
            "open 'Allow an app through Windows Firewall', press 'Change settings', find Python (or Thonny) and tick both Private and Public" if os.name == "nt" else
            f"your firewall has to let LAN-Link in. With ufw: sudo ufw allow from {get_lan_ip().rsplit('.', 1)[0]}.0/24"))

    # My camera, and everybody's pictures
    def _live_cam_button(self):
        me = self._live_me()
        if not me:
            return
        if self.live_cam:
            self._live_cam_off()
        elif me["show"]:
            self._live_cam_on()
        elif self._live_boss():
            self.live_show = True
            self._live("allow", uid=self.my_uid, what="cam")
        else:
            self._live("ask", what="cam")
        self._show_live()

    def _live_cam_on(self):
        me = self._live_me()
        if self.live_cam or not me or not me["show"] or self.hidden_by_eject:
            return
        if self.camera_win and self.camera_win.winfo_exists():
            self.camera_win.ui["close"]()         # only one window can use the camera
        self.live_cam_tries = 0
        run = self.live_run
        threading.Thread(target=lambda: self.event_queue.put(("cam_loaded", (run, load_camera_module()))), daemon=True).start()

    def _live_cam_start(self, run, cv2):
        me = self._live_me()
        if run is not self.live_run or not me or not me["show"] or self.live_cam or self.hidden_by_eject:
            return
        if cv2 is None:
            why = ADDON_ERRORS.get("camera")
            self._note(f"The camera add-on could not be loaded: {why}. Press Repair next to 'Camera'" if why else
                       "Showing your camera needs an add-on. Install 'Camera' and press the camera button again")
            self.open_addons()
            return
        self.live_cam = Camera(cv2, self.settings["camera"], (640, 480))
        self._video_on()
        self.live_video.cam = self.live_cam
        self._live("cam", on=True)
        self._show_live()

    def _live_cam_off(self, tell=True):
        cam, self.live_cam = self.live_cam, None
        if cam:
            cam.stopping.set()
            if self.live_video:
                self.live_video.cam = None
                self.live_video.pictures.pop(self.my_uid, None)
            if tell:
                self._live("cam", on=False)

    def _live_cam_next(self):
        """The next camera, when this one doesn't work or is the wrong one."""
        cam = self.live_cam
        if cam:
            cam.stopping.set()
            self.settings["camera"] = (cam.index + 1) % 5
            self.live_cam = Camera(cam.cv2, self.settings["camera"], (640, 480))
            if self.live_video:
                self.live_video.cam = self.live_cam

    def _live_cam_other(self):
        self.live_cam_tries = 0
        self._live_cam_next()
        self.settings.save()

    def _check_cam(self):
        cam = self.live_cam
        if cam and cam.error:
            if self.live_cam_tries < 4:
                self.live_cam_tries += 1
                self._live_cam_next()
            else:
                self._live_cam_off()
                self._note(f"No working camera was found. {no_camera_reason()}")
        elif cam and cam.frame is not None:
            self.live_cam_tries = 4

    def _video_on(self):
        """Ready to show pictures. Only when there are any, because it loads the camera add-on."""
        if not self.live_video:
            self.live_video = LiveVideo(self.my_uid)
            self.live_video.media = self.media

    def _video_tick(self, run):
        if run is not self.live_run or not self._live_me():
            return
        win = self.live_win
        if win and win.winfo_exists():
            self._draw_video(win)
        self.root.after(45, self._video_tick, run)

    def _draw_video(self, win):
        """Everybody who shows their camera, next to each other."""
        stage, video = win.ui["stage"], self.live_video
        shown = [p for p in self.live["people"] if p["cam"] and (p["uid"] != self.my_uid or self.live_cam)]
        if shown:
            self._video_on()
            video = self.live_video
        else:
            if stage.winfo_manager():
                stage.pack_forget()
                stage.delete("all")
                win.pictures = {}
            return
        if not stage.winfo_manager():
            stage.pack(fill="both", expand=True, padx=12, pady=(0, 8), before=win.ui["box"])
            win.ui["box"].pack_configure(expand=False)
            if win.winfo_height() < 640:
                win.geometry(f"{max(700, win.winfo_width())}x680")
        most = 9
        width, height = stage.winfo_width(), stage.winfo_height()
        seen = shown[:most]
        cols = min(range(1, len(seen) + 1), key=lambda c: -min(width / c / 4, height / -(-len(seen) // c) / 3))      # the biggest pictures
        rows = -(-len(seen) // cols)
        w, h = max(40, width // cols), max(40, height // rows)
        video.size = (w - 6, h - 6)
        layout = (width, height, tuple((p["uid"], p["name"]) for p in shown))
        if win.layout != layout:
            win.layout, win.pictures = layout, {}
            stage.delete("all")
            for i, p in enumerate(seen):
                x, y = i % cols * w, i // cols * h
                stage.create_rectangle(x + 3, y + 3, x + w - 3, y + h - 3, fill="#16181D", outline="", tags=f"edge{p['uid']}", width=3)
                stage.create_text(x + w // 2, y + h // 2, text="...", fill="#9AA0AB", width=w - 20, justify="center", tags=f"wait{p['uid']}")
                stage.create_image(x + w // 2, y + h // 2, tags=f"pic{p['uid']}")
                name = p["name"] + (" (you)" if p["uid"] == self.my_uid else "") + (f"   +{len(shown) - most} more" if i == most - 1 and len(shown) > most else "")
                for off, colour in ((1, "#000000"), (0, "#FFFFFF")):
                    stage.create_text(x + 12 + off, y + h - 10 + off, anchor="sw", text=name, fill=colour, font=("", 10, "bold"))
        now = time.time()
        for p in seen:
            uid = p["uid"]
            talks = now - (self.live_heard.get(uid, 0) if uid != self.my_uid else self.live_mic.heard if self.live_mic else 0) < 0.4
            stage.itemconfigure(f"edge{uid}", outline="#2F9E44" if talks else "")
            picture = video.pictures.get(uid)
            if picture is None:
                stage.itemconfigure(f"wait{uid}", text="Seeing video needs an add-on: Menu > Settings and extras > Add-ons > Camera" if video.blind else
                                    "The camera is starting...")
            elif win.pictures.get(uid, (0,))[0] != picture[0]:
                image = tk.PhotoImage(master=win, data=picture[3], format="ppm")
                stage.itemconfigure(f"pic{uid}", image=image)
                win.pictures[uid] = (picture[0], image)          # Tk needs it to be kept

    def open_live(self):
        if not self._live_me() or self.hidden_by_eject:
            return
        if self.live_win and self.live_win.winfo_exists():
            self.live_win.lift()
            return
        win = self.live_win = self._popup("Live" if self.live["kind"] == "room" else "Call", "500x470")
        win.minsize(460, 340)
        win.layout, win.pictures = None, {}
        t = self.theme
        title = ttk.Label(win, font=("", 13, "bold"), padding=(14, 12, 14, 2))
        title.pack(anchor="w")
        info = ttk.Label(win, style="Muted.TLabel", padding=(14, 0, 14, 8), wraplength=450, justify="left")
        info.pack(anchor="w")
        row = ttk.Frame(win, padding=12)
        row.pack(side="bottom", fill="x")
        mic = ttk.Button(row, style="Accent.TButton", command=self._live_mic_button)
        mic.pack(side="left")
        cam = ttk.Button(row, command=self._live_cam_button)
        cam.pack(side="left", padx=6)
        leave = ttk.Button(row, command=self.leave_live)
        leave.pack(side="right")
        level = ttk.Progressbar(win, maximum=100)
        level.pack(side="bottom", fill="x", padx=14)
        hum = tk.BooleanVar(win, self.settings["no_hum"])
        extra = ttk.Frame(win, padding=(14, 0, 14, 6))
        extra.pack(side="bottom", fill="x")
        ttk.Checkbutton(extra, text="Remove steady hums from my microphone", variable=hum, command=lambda: self._live_hum(hum.get())).pack(side="left")
        ttk.Button(extra, text="Test sound", style="Small.TButton", command=self._live_test_sound).pack(side="right")
        other = ttk.Button(extra, text="Other camera", style="Small.TButton", command=self._live_cam_other)
        stage = tk.Canvas(win, bg="#0B0C0F", highlightthickness=0, width=300, height=200)
        box = tk.Text(win, state="disabled", wrap="word", relief="flat", padx=14, pady=8, bg=t["chat_bg"], fg=t["chat_fg"], cursor="arrow",
                      font=self.chat_font, highlightthickness=0, spacing1=4, spacing3=4, height=5)
        box.pack(fill="both", expand=True, padx=12, pady=(0, 10))
        box.tag_configure("head", font=("", 9, "bold"), foreground=t["muted"])
        box.tag_configure("off", foreground=t["muted"])
        box.tag_configure("on", foreground="#2F9E44", font=("", 11, "bold"))
        box.tag_configure("link", foreground=t["accent"], underline=True)
        box.tag_bind("link", "<Enter>", lambda e: box.configure(cursor="hand2"))
        box.tag_bind("link", "<Leave>", lambda e: box.configure(cursor="arrow"))
        box.tag_bind("link", "<Button-1>", self._live_click)
        win.ui = {"title": title, "info": info, "mic": mic, "cam": cam, "other": other, "stage": stage, "leave": leave, "box": box, "level": level, "shown": None}
        self._show_live()

    def _live_click(self, event):
        box = event.widget
        for tag in box.tag_names(f"@{event.x},{event.y}"):
            if tag.startswith(("allow|", "stop|")):
                do, uid, what = tag.split("|")
                self._live(do, uid=int(uid), what=what)

    def _show_live(self):
        me = self._live_me()
        if not me:
            return
        g, now = self.live, time.time()
        talkers = [p for p in g["people"] if p["talk"]]
        quiet = [p for p in g["people"] if not p["talk"]]
        speaking = {u for u, at in self.live_heard.items() if now - at < 0.4}
        if self.live_mic and now - self.live_mic.heard < 0.4 and (self.talk_down or not self._push_mode()):
            speaking.add(self.my_uid)
        key = self._key_label(self.settings["talk_key"])
        waits = self._push_mode() and not self.talk_down
        state = (f"hold {key} to talk" if waits and me["talk"] else "🎤 your microphone is ON" if self.live_mic and not waits else
                 "your microphone is off")
        call, owner = g["kind"] != "room", g["kind"] == "room" and me["uid"] == g["host"]
        self.live_var.set(f"{'🔴 You are live' if owner else self._live_title(g)}   |   {len(g['people'])} here   |   {state}"
                          + ("   |   📷 your camera is ON" if self.live_cam else ""))
        self.live_leave_btn.configure(text="Hang up" if call else "End" if owner else "Leave")
        if not self.live_bar.winfo_manager():
            self.live_bar.pack(fill="x", pady=(0, 4))
        win = self.live_win
        if not win or not win.winfo_exists():
            return
        ui = win.ui
        ui["title"].configure(text=self._live_title(g))
        if self.live_out is None or self.live_out.error:
            tip = f"You can't hear anybody: {self.live_out.error if self.live_out else self.live_out_error}. Press Test sound to try again."
        elif now - self.live_tested < 5:
            tip = "You should hear two beeps now. If not, check the volume and which speakers this computer uses."
        elif self.live_mic and self.live_mic.level <= SILENCE and now - self.live_mic_since > 2.5:
            tip = "No sound from your microphone yet. Choose another one with Menu > Settings and extras."
        elif g["ringing"]:
            tip = "Ringing..."
        elif not self.media or len(self.media.ready) < 2:
            tip = f"Connecting to {g['via']['name'] if g.get('via') else 'the other'}'s computer..."
        elif call and len(g["people"]) == 1:
            tip = "Waiting for the others to join."
        elif me["muted"]:
            tip = "You are muted in the whole room, so you can only listen."
        elif any(now - at < 1.5 for at in self.live_mics.values()):
            tip = "Sound is coming in. If you hear nothing, press Test sound and check your volume."
        elif me["talk"] and self._push_mode():
            tip = "Everybody can hear you now." if self.talk_down else f"Hold {key} to talk. You can change this in Settings."
        elif me["talk"] and not self.live_mic:
            tip = "Nobody can hear you yet. Turn on your microphone " + ("" if g.get("voice_only") else "or camera ") + "with the buttons below."
        elif me["talk"]:
            tip = "Use headphones if you can, or people hear themselves back."
        else:
            tip = "You are listening. Nobody can hear you."
        ui["info"].configure(text=tip)
        by_key = me["talk"] and self._push_mode()
        ui["mic"].configure(text=("🎤 Microphone on" if self.live_mic else f"Hold {key} to talk") if by_key else "Turn off my microphone" if self.live_mic else "Turn on my microphone" if me["talk"] else
                            "Unmute myself" if self._live_boss() else "Don't ask to talk" if me["hand"] else "✋ Ask to talk")
        ui["mic"].state(["disabled" if me["muted"] or by_key else "!disabled"])
        ui["cam"].configure(text="📷 Turn off my camera" if self.live_cam else "📷 Turn on my camera" if me["show"] or self._live_boss() else
                            "Don't ask for the camera" if me["cam_hand"] else "📷 Ask to show my camera")
        if g.get("voice_only"):
            ui["cam"].configure(text="Voice only")
        ui["cam"].state(["disabled" if me["muted"] or g.get("voice_only") else "!disabled"])
        if bool(self.live_cam) != bool(ui["other"].winfo_manager()):
            ui["other"].pack(side="right", padx=4) if self.live_cam else ui["other"].pack_forget()
        ui["leave"].configure(text="Hang up" if call else "End the live" if owner else "Leave")
        ui["level"]["value"] = min(100, 100 * (self.live_mic.output / 20000) ** 0.5) if self.live_mic else 0
        boss = self._live_boss()
        on = {u for u, at in self.live_mics.items() if now - at < 1.5} | ({self.my_uid} if self.live_mic else set())
        shown = (json.dumps(g["people"]), tuple(sorted(speaking)), tuple(sorted(on)), boss)
        if shown == ui["shown"]:
            return
        ui["shown"] = shown
        box, top = ui["box"], ui["box"].yview()[0]
        box.configure(state="normal")
        box.delete("1.0", "end")
        asking = [] if call else [(p, hand, what, text) for p in g["people"] for hand, what, text in
                                  (("hand", "mic", "asks to talk"), ("cam_hand", "cam", "asks to show their camera")) if p[hand]]
        if asking:
            box.insert("end", f"REQUESTS ({len(asking)})\n", "head")
            for p, _, what, text in asking:
                box.insert("end", "✋ " + ("You" if p["uid"] == self.my_uid else p["name"]) + " " + text.replace("asks", "asked" if p["uid"] == self.my_uid else "asks"))
                if boss:
                    for label, do in (("Yes", "allow"), ("No", "stop")):
                        box.insert("end", "   ")
                        box.insert("end", label, ("link", f"{do}|{p['uid']}|{what}"))
                box.insert("end", "\n")
            box.insert("end", "\n")
        for head, people in (("IN THE CALL" if call else "CAN TALK", talkers), ("LISTENING", quiet)):
            if call and not people:
                continue
            box.insert("end", f"{head} ({len(people)})\n", "head")
            for p in people:
                talks, mine = p["uid"] in speaking, p["uid"] == self.my_uid
                box.insert("end", f"{'🔊' if talks else '🎤' if p['uid'] in on else '🔇'} ", "on" if talks else ())
                box.insert("end", p["name"], "on" if talks else () if p["talk"] else "off")
                notes = [n for n, yes in (("host of this live", p["uid"] == g["host"] and not call), ("you", mine), ("camera on", p["cam"]),
                                          ("microphone off", p["talk"] and p["uid"] not in on), ("muted in the room", p["muted"])) if yes]
                box.insert("end", f" ({', '.join(notes)})" if notes else "", "off")
                if boss and not mine and not p["muted"] and p["uid"] != g["host"]:
                    for what, may, yes, no in (("mic", p["talk"], "Let them talk", "Mute"), ("cam", p["show"], "Allow camera", "Stop camera")):
                        box.insert("end", "   ")
                        box.insert("end", no if may else yes, ("link", f"{'stop' if may else 'allow'}|{p['uid']}|{what}"))
                box.insert("end", "\n")
            box.insert("end", "\n" if people else "Nobody\n\n", "off")
        box.configure(state="disabled")
        box.yview_moveto(top)

    def _live_tick(self, run):
        if run is not self.live_run or not self._live_me():
            return
        if self.live_mic and self.live_mic.error:
            self._note(f"The microphone stopped: {self.live_mic.error}")
            self._live_mic_off()
        self._check_cam()
        self._show_live()
        self.root.after(200, self._live_tick, run)

    # ------------------------------------------------------------------
    #  Events from the network
    # ------------------------------------------------------------------
    def _pause_chat(self):
        if self.chat_paused:
            self._note("Chat is already paused. Type /unpause to resume")
            return
        self.chat_paused = True
        self.paused_buffer = []
        self._note("Chat paused (only on your screen). New messages are held until you type /unpause")

    def _unpause_chat(self):
        if not self.chat_paused:
            self._note("Chat is not paused")
            return
        self.chat_paused = False
        held, self.paused_buffer = self.paused_buffer, []
        for kind, payload in held:
            self._chat_event(kind, payload)
        self._note(f"Chat resumed. Loaded {sum(1 for k, _ in held if k in ('chat', 'msg'))} new message(s)")

    def _chat_event(self, kind, payload):
        """Events that change the chat screen. They are held back while it is paused."""
        if self.chat_paused:
            self.paused_buffer.append((kind, payload))
        elif kind == "chat":
            self._append_chat(payload)
        elif kind == "msg":
            self._show_message(payload)
        elif kind == "msg_upd":
            self._update_message(payload)
        elif kind == "msg_del":
            if self.compose_mode and self.compose_mode[1] == payload:
                self._cancel_compose()
            self._delete_entry(self.msg_entry_no.get(payload))
        elif kind == "invite":
            if self._is_ignored_name(payload["from"]):
                return
            text = f"{payload['from']} invited you to {payload['game']}."
            self._add_entry({"line": text}, [(text + "  ", ("alert",)),
                                             ("[Play]", ("url", "link", f"act|{'join' if payload.get('table') else 'ttt'}|{int(payload['gid'])}")), ("\n", ())])
            self._notify(payload["from"], f"invited you to {payload['game']}", important=True)
        elif kind == "clear_chat":
            self._clear_chat_screen()

    def _drain_queue(self):
        try:
            for _ in range(400):      # a limit, so a very busy room can't freeze the window
                kind, payload = self.event_queue.get_nowait()
                try:
                    self._handle_event(kind, payload)
                except Exception as e:      # one bad event must never stop the others
                    print(f"LAN-Link: ignored a bad '{kind}' event ({e!r})", file=sys.stderr)
        except queue.Empty:
            pass
        # A game of pong needs its news faster than a chat does
        self.root.after(12 if any("live" in ui for ui in self.tables.values()) else 60, self._drain_queue)

    def _handle_event(self, kind, payload):
        if kind in ("chat", "msg", "msg_upd", "msg_del", "invite", "clear_chat"):
            self._chat_event(kind, payload)
        elif kind == "search_note":
            self.search_status_var.set(payload)
        elif kind == "rooms_found":
            self._populate_rooms(payload)
        elif kind == "talk_key":
            if not payload:
                self._talk_release()
            elif not self._is_focused():         # LAN-Link's own windows see the key themselves
                self._talk_press(payload[0])
        elif kind == "eject_tap":
            self._register_eject_tap(*payload)
        elif kind == "users":
            if payload != self.users:
                self.users = payload
                self._show_users()
        elif kind == "files":
            self.files = payload
            self._show_files()
        elif kind == "warns":
            self.warns = payload
            self._show_users()
        elif kind == "warning":
            self._show_warning(payload)
        elif kind == "song":
            session, fid, path, error = payload
            if session == self.session_no:
                self.song_loading.discard(fid)
                if path:
                    self.song_files[fid] = path
                if self.song_wanted == fid:
                    self.song_wanted = None
                    if error:
                        self._note(f"Could not play this MP3: {error}")
                    else:
                        self.play_song(fid)
        elif kind == "todos":
            self.todos = payload
            self._show_todos()
        elif kind == "timer":
            self.timer = {"label": str(payload["label"]), "ends": time.time() + payload["left"]} if payload else None
            if payload:
                self.timer_bar.pack(fill="x", pady=(0, 4))
            else:
                self.timer_bar.pack_forget()
                self.top_bars.configure(height=1)
            self._show_countdowns()
        elif kind == "timer_done":
            self._note(f"⏰ Time is up: {payload}")
            self._notify("Time is up", payload, important=True)
        elif kind == "table":
            self._on_table(payload)
        elif kind == "snake":
            self._on_snake(payload)
        elif kind == "ball":
            ui = self.tables.get(payload["gid"])
            if ui:
                ui["live"] = dict(payload, at=time.perf_counter())
        elif kind.startswith("group"):
            self._on_group(kind, payload)
        elif kind == "voice_out":
            session, line, error = payload
            if session == self.session_no and (error or not self._send(line)):
                self._note(error or "The voice message was not sent because you are offline")
        elif kind == "photo_data":
            threading.Thread(target=self._photo_bg, args=(int(payload["id"]), str(payload["data"]), self.session_no), daemon=True).start()
        elif kind == "photo_ready":
            self._photo_ready(*payload)
        elif kind == "photo_open":
            self._show_photo(*payload)
        elif kind == "send_ready":
            session, line, error, offline = payload
            if session == self.session_no and (error or not self._send(line)):
                self._note(error or offline)
        elif kind == "mic_test":
            if self.mic_win and self.mic_win.winfo_exists():
                try:
                    Player.play(payload)
                except (OSError, RuntimeError) as e:
                    self._note(f"The microphone works, but the sound could not be played: {e}")
        elif kind == "voice_data":
            threading.Thread(target=self._decode_voice_bg, args=(int(payload["id"]), payload["data"], self.session_no),
                             daemon=True).start()
        elif kind == "voice_ready":
            session, mid, path = payload
            if session == self.session_no:
                self.voice_files[mid] = path
                if self.voice_wanted == mid:
                    self.voice_wanted = None
                    self.play_voice(mid)
        elif kind == "sketch":
            self._on_sketch(payload)
        elif kind == "nudge":
            self._on_nudge(payload)
        elif kind == "typing" and self._is_ignored_name(payload):
            pass
        elif kind == "typing":
            self.typing[payload] = time.time()
            self._show_typing()
        elif kind == "pin":
            self.pinned = payload
            if payload:
                self.pin_var.set(f"📌 {payload['user']}: {payload['text']}")
                self.pin_bar.pack(fill="x", pady=(0, 4))
            else:
                self.pin_bar.pack_forget()
                self.top_bars.configure(height=1)
        elif kind == "draw":
            if self._board_open():
                self.board_items["all"]["strokes"].append(payload)
                if self.board_mode == "all":
                    self._draw_stroke(payload)
        elif kind == "draw_clear":
            self.board_items["all"] = {"strokes": [], "texts": {}}
            if self._board_open() and self.board_mode == "all":
                self._board_paint()
        elif kind == "board_text":
            self._board_text(payload, "all")
        elif kind == "live":
            self._on_lives(payload)
        elif kind == "call_end":
            self._on_call_end(payload)
        elif kind == "bridge":
            self.hub.update(payload)
        elif kind == "firewall":
            self._on_firewall(payload)
        elif kind == "unreachable":
            if self.media and payload == self.media_way["epoch"]:
                self._live("unreachable", epoch=payload)
        elif kind == "cam_loaded":
            self._live_cam_start(*payload)
        elif kind == "game":
            self._update_game(payload)
        elif kind == "nick":
            self.my_username = payload
            if self.last_join:
                self.last_join["username"] = payload      # keep the new name when reconnecting
            self._set_header()
        elif kind == "share_ready":
            path, session, gc = payload
            if self.connected and session == self.session_no:
                self._register_share(path, gc)
        elif kind == "registered":
            path = self.pending_shares.pop(payload["nonce"], None)
            if path:
                self.my_shared_files[int(payload["fid"])] = path
                self.file_gc[int(payload["fid"])] = self.pending_gc.pop(payload["nonce"], None)
        elif kind == "download":
            self.root.after_idle(self._start_direct_download, payload)
        elif kind == "export_report":
            self.root.after_idle(self._export_report, payload)
        elif kind == "join_error":
            self.join_status_var.set(payload)
            self.confirm_join_btn.configure(state="normal")
        elif kind == "host_error":
            if self.room_server:
                self.room_server.stop()
                self.room_server = None
            self.is_host = False
            self.host_status_var.set(payload)
            self.start_hosting_btn.configure(state="normal")
        elif kind == "joined":
            self._on_joined(payload)
        elif kind == "reconnect_error":
            session, error = payload
            if session == self.session_no:
                self._try_reconnect(error)
        elif kind == "lost":
            if payload is self.sock and self.connected:
                self.connected = False
                self._live_off()
                self._on_lives([])
                self.hub.update([])
                self.users = []
                self._show_users()
                if self.settings["auto_reconnect"] and self.last_join and not self.is_host and not self.last_join["verified"]:
                    self.reconnect_tries = 0
                    self._note("Connection lost. Trying to reconnect...")
                    self._try_reconnect()
                else:
                    self._go_home_with("Lost connection to the room.")
        elif kind == "disconnected":
            sock, reason = payload
            if sock is self.sock and self.connected:
                self._go_home_with(reason)

    def _go_home_with(self, reason):
        self.connected = False
        self._reset_to_home()
        if not self.hidden_by_eject:
            self.root.after_idle(lambda: messagebox.showinfo("Disconnected", reason, parent=self.root))

    def _set_header(self):
        where = f"Hosting: {self.room_name} @ {get_lan_ip()}:{self.room_server.port}" if self.is_host and self.room_server else f"Room: {self.room_name}"
        self.header_var.set(f"{where}  |  You are: {self.my_username}" + ("  🔐" if self.connection_encrypted else ""))

    def _on_joined(self, info):
        if info["session"] != self.session_no:
            return
        again = self.reconnect_tries > 0
        if again:
            self.photo_busy = None
        self.reconnect_tries = 0
        self.my_username, self.my_uid, self.room_name = info["username"], info["uid"], info["room"]
        self.resume_token = info["token"]
        self._set_header()
        self._show_chat()
        self._send_move_timer()
        self._apply_limits()
        self._send("MEDIA_AT:" + json.dumps({"port": self.file_server_port, "fp": self.identity_fp if self.connection_encrypted else NO_FINGERPRINT}))
        self.settings["username"] = info["wanted_name"]
        if self.is_host:
            self.settings["room_name"] = info["room"]
        self.settings.save()
        if again:
            old, self.my_shared_files = list(self.my_shared_files.items()), {}
            for fid, path in old:
                self._register_share(path, self.file_gc.get(fid))
            if self.board and self.board.winfo_exists():
                self._send("DRAW_SYNC")

    def _send_move_timer(self):
        self._send(f"GAMETIMER:{int(self.settings['move_timer'])}")

    def _try_reconnect(self, error=""):
        self.reconnect_tries += 1
        if self.reconnect_tries > 8:
            self._go_home_with(f"Lost connection to the room, and reconnecting did not work. {error}".strip())
            return
        session = self.session_no

        def go():
            if session == self.session_no and self.last_join:
                j = self.last_join
                threading.Thread(target=self._connect_and_login, daemon=True,
                                 args=(j["host"], j["port"], j["room"], j["password"], j["username"], j["email"]),
                                 kwargs={"is_host_error_target": "reconnect_error", "encrypted": j["encrypted"]}).start()
        self.root.after(min(5000, 1000 * self.reconnect_tries), go)

    def _show_typing(self):
        now = time.time()
        self.typing = {n: t for n, t in self.typing.items() if now - t < 4.5}
        names = list(self.typing)
        self.typing_var.set("" if not names else (f"{names[0]} is typing..." if len(names) == 1 else
                            f"{', '.join(names[:3])} are typing..." if len(names) <= 3 else "Several people are typing..."))

    def _report_traffic(self):
        found = self.hub.report() if self.connected else None
        if found:
            self._send("LIVE_LOAD:" + json.dumps(found))

    def _every_second(self):
        self._report_traffic()
        self._show_typing()
        self._show_countdowns()
        if self.connected and self.sock:
            now = time.time()
            if now - self.last_rx > DEAD_AFTER_SECONDS:
                try:
                    self.sock.shutdown(socket.SHUT_RDWR)     # wakes the receiving thread, which reports the loss
                except OSError:
                    pass
                self.event_queue.put(("lost", self.sock))
            elif now - getattr(self, "_last_beat", 0) > HEARTBEAT_SECONDS:
                self._last_beat = now
                self._send("PING:auto")
        self.root.after(1000, self._every_second)

    def _plain_history(self):
        """The chat on screen as text lines, for /save and /export."""
        out = []
        for e in self.entries.values():
            if "msg" in e:
                m = self.messages[e["msg"]]
                out.append("".join(p for p, _ in self._message_pieces(m) if isinstance(p, str)).rstrip("\n"))
            else:
                out.append("".join(p for p, _ in self._line_pieces(e["line"])).rstrip("\n"))
        return out

    def save_chat(self):
        safe_room = re.sub(r"[^A-Za-z0-9_-]+", "_", self.room_name).strip("_") or "room"
        path = self._pick("asksaveasfilename", parent=self.root, title="Save chat", defaultextension=".txt",
                                            initialfile=f"LAN-Link_{safe_room}_{time.strftime('%Y%m%d_%H%M%S')}.txt",
                                            filetypes=[("Text Files", "*.txt")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(self._plain_history()) + "\n")
            self._note(f"Chat saved to {path}")
        except OSError as e:
            self._note(f"Could not save the chat: {e}")

    def _export_report(self, data):
        stamp = time.strftime("%Y%m%d_%H%M%S")
        safe_room = re.sub(r"[^A-Za-z0-9_-]+", "_", data.get("room", "room")).strip("_") or "room"
        path = self._pick(
            "asksaveasfilename",
            parent=self.root,
            title="Export Chat Report",
            defaultextension=".txt",
            initialfile=f"LAN-Link_Report_{safe_room}_{stamp}.txt",
            filetypes=[("Text Files", "*.txt")],
        )
        if not path:
            self._note("Export cancelled")
            return

        users = data.get("users", [])
        yn = lambda v: "Yes" if v else "No"
        bar = "=" * 60
        out = [
            bar,
            f"LAN-Link {VERSION} - Chat Report",
            bar,
            f"Room:            {data.get('room', '')}",
            f"Server:          {data.get('server', '')}",
            f"Exported by:     {data.get('exported_by', '')}",
            f"Exported at:     {time.strftime('%Y-%m-%d %H:%M:%S')}",
            f"Room locked:     {yn(data.get('locked'))}",
            f"Join-muted:      {yn(data.get('join_muted'))}",
            f"Verified room:   {yn(data.get('verified_room'))}" + (f" (domain: {data['domain']})" if data.get("domain") else ""),
            f"Shared files:    {data.get('shared_files', 0)}",
            f"Banned entries:  {data.get('banned', 0)}",
            "",
            f"[Users Online: {len(users)}]",
        ]
        for i, u in enumerate(users, 1):
            out.append(f"  {i}. {u['username']}")
            out.append(f"       IP:       {u['ip']}")
            out.append(f"       Role:     {u['role']}")
            out.append(f"       AFK:      {yn(u['afk'])}")
            out.append(f"       Muted:    {yn(u['muted'])}")
            out.append(f"       Email:    {u['email'] or '(unverified)'}")
            out.append(f"       Status:   {u['status'] or '(none)'}")
        history = self._plain_history()
        out += ["", bar, f"[Loaded Chat - {len(history)} line(s)]", bar]
        out += history
        out += ["", "[End Of Report]", ""]

        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(out))
            self._note(f"Report exported to {path}")
        except OSError as e:
            self._note(f"Export failed: {e}")

    # ------------------------------------------------------------------
    #  Leaving
    # ------------------------------------------------------------------
    def _reset_to_home(self):
        self.session_no += 1
        self._close_popups()
        self._close_socket()
        if self.is_host and self.room_server:
            self.room_server.stop()
            self.room_server = None
        self.is_host = False
        self.my_username = ""
        self._show_home()

    def search_rooms(self):
        self.search_status_var.set("Searching for rooms...")
        self.search_btn.configure(state="disabled")
        self.rooms_listbox.delete(0, "end")
        self.load_more_btn.pack_forget()
        threading.Thread(target=self._search_rooms_bg, daemon=True).start()

    def _search_rooms_bg(self):
        rooms = discover_rooms()
        self.event_queue.put(("rooms_found", rooms))

    def find_room_by_ip(self):
        ip = self.direct_ip_var.get().strip()
        if not ip:
            return
        self.search_status_var.set(f"Contacting {ip}...")
        threading.Thread(target=self._find_room_by_ip_bg, args=(ip,), daemon=True).start()

    def _find_room_by_ip_bg(self, ip):
        result = discover_direct(ip)
        if result is None:
            self.event_queue.put(("search_note", f"'{ip}' is not a valid IP address."))
        elif not result:
            self.event_queue.put(("search_note", f"No LAN-Link room answered at {ip}."))
        else:
            merged = {(r["host"], r["port"]): r for r in self.all_discovered_rooms}
            for r in result:
                merged[(r["host"], r["port"])] = r
            self.event_queue.put(("rooms_found", list(merged.values())))

    def _populate_rooms(self, rooms):
        self.all_discovered_rooms = rooms
        self._apply_filter()
        self.search_btn.configure(state="normal")

    def _apply_filter(self):
        query = self.room_filter_var.get().strip().lower()
        if query:
            self.filtered_rooms = [r for r in self.all_discovered_rooms if query in r["room"].lower()]
        else:
            self.filtered_rooms = self.all_discovered_rooms.copy()

        self.rooms_loaded_count = 0
        self.displayed_rooms = []
        self.rooms_listbox.delete(0, "end")
        self.load_more_btn.pack_forget()

        if not self.all_discovered_rooms:
            self.search_status_var.set("No rooms found.")
        else:
            self.search_status_var.set(f"Found {len(self.all_discovered_rooms)} room(s).")
            self._load_more_rooms()

    def _load_more_rooms(self):
        start = self.rooms_loaded_count
        end = start + 25
        chunk = self.filtered_rooms[start:end]

        for room in chunk:
            self.displayed_rooms.append(room)
            tags = []
            if room["users"]:
                tags.append(f"{room['users']}{'/' + str(room['max_users']) if room['max_users'] else ''} online")
            if room["version"] != PROTOCOL: tags.append(f"⚠️ Version {room['version']}")
            if room["has_password"]: tags.append("🔒 Password")
            if room["is_verified"]: tags.append("✓ Verified")
            if room.get("join_muted"): tags.append("🔇 Auto-Mute [M]")
            if room.get("encrypted"):
                tags.append("🔐 Encrypted" if HAS_CRYPTO else "🔐 Encrypted - needs an add-on")
            else:
                tags.append("🔓 Unencrypted")
            tag_str = f"  ({', '.join(tags)})" if tags else ""
            self.rooms_listbox.insert("end", room["room"] + tag_str)

        self.rooms_loaded_count += len(chunk)

        if self.rooms_loaded_count < len(self.filtered_rooms):
            self.load_more_btn.pack(side="bottom", fill="x")
        else:
            self.load_more_btn.pack_forget()

    def select_room(self):
        selection = self.rooms_listbox.curselection()
        if not selection:
            messagebox.showinfo("Pick a room", "Select a room from the list first.")
            return

        self.selected_room = self.displayed_rooms[selection[0]]

        if self.selected_room.get("encrypted") and not HAS_CRYPTO:
            if messagebox.askyesno(
                    "Encryption add-on needed",
                    f"'{self.selected_room['room']}' is an encrypted room, and joining it needs a free add-on.\n\n"
                    "Install it now? You can join as soon as it is ready.", parent=self.root):
                self.open_addons("crypto")
            self.selected_room = None
            return

        if self.selected_room["version"] != PROTOCOL:
            if not messagebox.askyesno("Version Mismatch Warning", f"Warning: This room is running version {self.selected_room['version']}, but you are running {PROTOCOL}.\n\nDo you still want to attempt joining?"):
                return

        self.join_room_label_var.set(f"Joining: {self.selected_room['room']}")
        self.join_status_var.set("")
        self.pw_entry.delete(0, "end")
        self.join_email_entry.delete(0, "end")
        self.username_entry.delete(0, "end")
        self.username_entry.insert(0, self.settings["username"])

        if self.is_user_verified:
            self.join_email_entry.insert(0, self.user_email)

        if self.selected_room["has_password"]:
            self.pw_label.grid()
            self.pw_entry.grid()
        else:
            self.pw_label.grid_remove()
            self.pw_entry.grid_remove()

        if self.selected_room["is_verified"]:
            self.join_email_label.grid()
            self.join_email_entry.grid()
        else:
            self.join_email_label.grid_remove()
            self.join_email_entry.grid_remove()

        self._show_join()

    def start_hosting(self):
        room = self.host_room_entry.get().strip()
        if not room:
            self.host_status_var.set("Room name is required.")
            return
        username = self.host_username_entry.get().strip()
        if not username:
            self.host_status_var.set("Username is required.")
            return

        is_verified = self.is_verified_var.get()
        domain_rest = self.domain_entry.get().strip()
        smtp_sender = self.smtp_email_entry.get().strip()
        smtp_pw = self.smtp_pw_entry.get().strip()

        if is_verified and (not smtp_sender or not smtp_pw):
            self.host_status_var.set("Sender Email & App Password required for Verified Server.")
            return

        password = self.host_pw_entry.get()
        encrypted = bool(self.encrypt_var.get()) and HAS_CRYPTO

        self.settings["remember_room"] = bool(self.remember_var.get())
        self.host_status_var.set("Starting room...")
        self.start_hosting_btn.configure(state="disabled")
        threading.Thread(
            target=self._start_hosting_bg,
            args=(room, password, username, is_verified, domain_rest, smtp_sender, smtp_pw, encrypted),
            daemon=True
        ).start()

    def _start_hosting_bg(self, room, password, username, is_verified, domain_rest, smtp_sender, smtp_pw, encrypted=False):
        server = RoomServer(room, password, is_verified, domain_rest, smtp_sender, smtp_pw, encrypted=encrypted)
        folder = _config_dir()
        if self.settings["remember_room"] and folder:
            server.remember_as(os.path.join(folder, "room_" + hashlib.sha256(room.lower().encode("utf-8")).hexdigest()[:16] + ".json"))
        port = server.start()
        if port is None:
            self.event_queue.put(("host_error", "Failed to bind network port."))
            return

        self.room_server = server
        self.is_host = True

        host_email = self.user_email if self.is_user_verified else "Server-Host"
        self._connect_and_login("127.0.0.1", port, room, password, username, user_email=host_email,
                                is_host_error_target="host_error", pinned_fp=server.fingerprint,
                                encrypted=encrypted)

    def confirm_join(self):
        if not self.selected_room:
            return
        username = self.username_entry.get().strip()
        if not username:
            self.join_status_var.set("Username is required.")
            return

        user_email = self.join_email_entry.get().strip()
        if self.selected_room["is_verified"] and not user_email:
            self.join_status_var.set("Email is required for Verified Servers.")
            return

        password = self.pw_entry.get() if self.selected_room["has_password"] else ""

        self.join_status_var.set("Connecting...")
        self.confirm_join_btn.configure(state="disabled")
        self.is_host = False
        threading.Thread(
            target=self._connect_and_login,
            args=(self.selected_room["host"], self.selected_room["port"],
                  self.selected_room["room"], password, username, user_email),
            kwargs={"is_host_error_target": "join_error",
                    "encrypted": bool(self.selected_room.get("encrypted"))},
            daemon=True,
        ).start()

    def _confirm_server_key_change(self, host, old_fp, new_fp):
        """Ask the user (on the GUI thread) whether to trust a changed server identity."""
        answer = []
        def ask():
            answer.append(messagebox.askyesno(
                "Server identity changed",
                f"The encryption identity of {host} is different from the one you saved before.\n\n"
                f"Saved:  {format_fingerprint(old_fp)}\n"
                f"Now:    {format_fingerprint(new_fp)}\n\n"
                "This is normal if the host reset or reinstalled LAN-Link, but it can also mean "
                "someone on the network is intercepting your connection.\n\n"
                "Only continue if the host has confirmed the new fingerprint.\n\nConnect anyway?",
                icon="warning", default="no", parent=self.root))
        self.root.after(0, ask)
        while not answer:
            time.sleep(0.1)
        return answer[0]

    def _open_secure_connection(self, host, port, pinned_fp=None, encrypted=True):
        """Connect (and encrypt if the room is encrypted).
        Returns (socket, first_time_seeing_this_server or None when unencrypted)."""
        if not encrypted:
            raw = socket.create_connection((host, port), timeout=10)
            raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            return raw, None
        if not HAS_CRYPTO:
            raise HandshakeError("This room is encrypted and needs the 'cryptography' module, which isn't installed")
        expected = pinned_fp or KNOWN_HOSTS.get(host)
        for attempt in (1, 2):
            raw = socket.create_connection((host, port), timeout=10)
            raw.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            try:
                sock = secure_client_handshake(raw, expected_fp=expected)
            except ServerKeyMismatch as e:
                raw.close()
                if pinned_fp or attempt == 2 or not self._confirm_server_key_change(host, e.expected, e.got):
                    raise HandshakeError("Connection cancelled: the server's identity changed") from None
                KNOWN_HOSTS.set(host, e.got)
                expected = e.got
                continue
            except Exception:
                raw.close()
                raise
            first_time = expected is None
            if first_time and not pinned_fp:
                KNOWN_HOSTS.set(host, sock.peer_fp)
            return sock, first_time

    def _connect_and_login(self, host, port, room, password, username, user_email="", is_host_error_target="join_error", pinned_fp=None, encrypted=True):
        if encrypted and not HAS_CRYPTO:
            self.event_queue.put((is_host_error_target,
                                  "This room is encrypted and needs the 'cryptography' module (not installed)."))
            return
        session = self.session_no
        code_asked = False
        reconnecting = is_host_error_target == "reconnect_error"
        if reconnecting:
            fail = lambda reason: self.event_queue.put(("reconnect_error", (session, reason)))
        else:
            fail = lambda reason: self.event_queue.put((is_host_error_target, reason))
        try:
            sock, first_time = self._open_secure_connection(host, port, pinned_fp, encrypted)

            sock.settimeout(60)       # the host may need a while to send a verification email
            first = sock.recv(1024).decode("utf-8")
            if first.startswith("REJECT:"):
                sock.close()
                fail(first.split(":", 1)[1].strip())
                return
            sock.sendall((room + "\n").encode("utf-8"))

            reply = sock.recv(1024).decode("utf-8")
            if reply.startswith("REJECT:"):
                sock.close()
                fail(reply.split(":", 1)[1].strip())
                return

            if "ROOM_VERSION:" in reply:
                sock.sendall((PROTOCOL + "\n").encode("utf-8"))
                reply = sock.recv(1024).decode("utf-8")
                if reply.startswith("REJECT:"):
                    sock.close()
                    fail(reply.split(":", 1)[1].strip())
                    return

            if "ROOM_PASSWORD:" in reply:
                sock.sendall((password + "\n").encode("utf-8"))
                reply = sock.recv(1024).decode("utf-8")
                if reply.startswith("REJECT:"):
                    sock.close()
                    fail(reply.split(":", 1)[1].strip())
                    return

            if reply.startswith("NEED_EMAIL:"):
                sock.sendall((user_email + "\n").encode("utf-8"))

                reply = sock.recv(1024).decode("utf-8")
                if reply.startswith("REJECT:"):
                    sock.close()
                    fail(reply.split(":", 1)[1].strip())
                    return

                if reply.startswith("NEED_CODE:"):
                    code_asked = True
                    code_val = []
                    def ask_code():
                        c = simpledialog.askstring("2FA Verification", f"Enter the 6-digit code sent to {user_email}:", parent=self.root)
                        code_val.append(c or "")

                    self.root.after(0, ask_code)
                    while not code_val:
                        time.sleep(0.1)

                    sock.sendall((code_val[0] + "\n").encode("utf-8"))
                    reply = sock.recv(1024).decode("utf-8")
                    if reply.startswith("REJECT:"):
                        sock.close()
                        fail(reply.split(":", 1)[1].strip())
                        return
            else:
                sock.sendall((user_email + "\n").encode("utf-8"))

            sock.sendall((username + (f"\t{self.resume_token}" if reconnecting else "") + "\n").encode("utf-8"))
            raw = bytearray()
            while not raw.endswith(b"\n"):
                byte = sock.recv(1)
                if not byte or len(raw) > 8192:
                    raise OSError("the room closed the connection")
                raw += byte
            reply = raw.decode("utf-8", errors="replace").strip()
            if not reply.startswith("JOINED:"):
                sock.close()
                fail(reply.split(":", 1)[-1].strip())
                return
            info = json.loads(reply[7:])
            info.update(session=session, wanted_name=username)
            sock.settimeout(None)

        except (OSError, ValueError) as e:
            hint = ""
            if isinstance(e, OSError) and not isinstance(e, (ConnectionRefusedError, socket.timeout)):
                hint = " (if the host recently changed the room's encryption setting, refresh the room list and try again)"
            fail(f"Could not connect: {e}{hint}")
            return

        if session != self.session_no:      # the user gave up waiting and left
            sock.close()
            return
        self.last_rx = time.time()
        self.connection_encrypted = bool(encrypted)
        self.sock = sock
        self.connected = True
        self.last_join = {"host": host, "port": port, "room": info["room"], "password": password, "username": info["username"],
                          "email": user_email, "encrypted": encrypted, "verified": code_asked}
        if reconnecting:
            self.event_queue.put(("clear_chat", None))     # the room sends the recent messages again
        self.event_queue.put(("joined", info))
        if encrypted:
            fp_note = ("first time connecting - compare this with the host's /ip output" if first_time
                       else "matches the identity saved from last time")
            self.event_queue.put(("chat", f"SYS_ALERT:** Connection encrypted. Server fingerprint: {format_fingerprint(sock.peer_fp)} ({fp_note}) **"))
        else:
            self.event_queue.put(("chat", "SYS_ALERT:** This room is NOT encrypted - messages and files are sent in plain text on the network. **"))
        threading.Thread(target=self._receive_loop, args=(sock,), daemon=True).start()

    # ------------------------------------------------------------------
    #  Receiving
    # ------------------------------------------------------------------
    def _receive_loop(self, sock):
        put = self.event_queue.put
        simple = {"MSG:": "msg", "MSG_UPD:": "msg_upd", "MSG_DEL:": "msg_del", "USERS:": "users", "FILES:": "files", "WARNS:": "warns", "WARNING:": "warning", "PIN:": "pin",
                  "DRAW:": "draw", "TTT:": "game", "INVITE:": "invite", "TODO:": "todos", "TIMER:": "timer", "SKETCH:": "sketch",
                  "TABLE:": "table", "BALL:": "ball", "SNAKE:": "snake", "GROUP_UPD:": "group_upd", "GROUP_DEL:": "group_del", "LIVES:": "live", "CALL_END:": "call_end", "BRIDGE:": "bridge", "FIREWALL:": "firewall", "BTEXT:": "board_text", "GROUPS:": "groups", "GROUP_LOG:": "group_log", "GROUP_MSG:": "group_msg", "GROUP_INVITE:": "group_invite", "VOICE_DATA:": "voice_data", "PHOTO_DATA:": "photo_data", "EXPORT_REPORT_DATA:": "export_report",
                  "FILE_REGISTERED:": "registered", "FILE_HOST_INFO:": "download"}
        try:
            f_in = sock.makefile('r', encoding='utf-8', errors='ignore')
            while True:
                line = f_in.readline(4 * MAX_LINE_LEN)
                if not line:
                    break
                self.last_rx = time.time()
                text = line.rstrip("\r\n")
                if not text.strip():
                    continue
                try:
                    prefix = text[:text.find(":") + 1]
                    if prefix in simple:
                        put((simple[prefix], json.loads(text[len(prefix):])))
                    elif prefix in ("KICKED:", "BANNED:"):
                        put(("disconnected", (sock, text[len(prefix):])))
                        return
                    elif prefix == "PONG:":
                        if text == "PONG:user" and self.ping_sent:
                            put(("chat", f"[Server Info] Ping: {(time.perf_counter() - self.ping_sent) * 1000:.1f} ms"))
                            self.ping_sent = None
                    elif prefix == "TYPING:":
                        put(("typing", text[7:]))
                    elif prefix == "NUDGE:":
                        put(("nudge", text[6:]))
                    elif prefix == "TIMER_DONE:":
                        put(("timer_done", text[11:]))
                    elif prefix == "NICK:":
                        put(("nick", text[5:]))
                    elif prefix == "EJECT_LEVEL_SET:":
                        self.eject_level = min(3, max(0, int(text[16:])))
                    elif prefix == "FILE_TOKEN:":
                        _, fid, token = text.split(":", 2)
                        with self.file_tokens_lock:
                            self.file_tokens[token] = (int(fid), time.time() + 600)
                    elif text == "DRAW_CLEAR":
                        put(("draw_clear", None))
                    elif text == "CLEAR_CHAT_TRIGGER":
                        put(("clear_chat", None))
                    else:
                        put(("chat", text))
                except (ValueError, IndexError) as e:
                    print(f"LAN-Link: ignored a bad line from the room ({e})", file=sys.stderr)
        except (OSError, ValueError):
            pass
        put(("lost", sock))

    def _start_direct_download(self, info):
        """Ask where to save, then download in the background straight from the owner's computer."""
        asked, self.song_asked = self.song_asked, (None, 0)
        if asked[0] == info["fid"] and time.time() - asked[1] < 15:
            self.song_loading.add(info["fid"])
            threading.Thread(target=self._fetch_song_bg, args=(info, self.session_no), daemon=True).start()
            return
        name = safe_filename(info["name"])
        folder = self.settings["download_dir"]
        if info["fid"] in self.retry_paths:
            path = self.retry_paths.pop(info["fid"])
        elif folder and os.path.isdir(folder):
            stem, ext = os.path.splitext(name)
            path, n = os.path.join(folder, name), 1
            while os.path.exists(path):
                path, n = os.path.join(folder, f"{stem} ({n}){ext}"), n + 1
        else:
            path = self._pick("asksaveasfilename", title="Save downloaded file", initialfile=name, parent=self.root)
        if not path:
            return
        if any(t["state"] == "active" and t["path"] == path for t in self.transfers):
            self._note("That file is already being downloaded.")
            return
        t = self._new_transfer("down", name, 0, f"from {info['ip']}", path=path, fid=info["fid"])
        self.open_transfers()
        threading.Thread(target=self._download_bg, args=(t, info), daemon=True).start()

    def _download_bg(self, t, info):
        part = t["path"] + ".llpart"     # unfinished downloads keep this name, so they can be resumed
        s = None
        try:
            owner_fp = info["fp"]
            owner_plain = (owner_fp == NO_FINGERPRINT)
            if owner_plain and self.connection_encrypted:
                raise HandshakeError("The file owner is on an unencrypted connection, so the download was blocked to keep this encrypted room safe")
            if not owner_plain and not HAS_CRYPTO:
                raise HandshakeError("This file is shared over an encrypted connection and needs the 'cryptography' module, which isn't installed")

            sha = hashlib.sha256()
            have = 0
            if os.path.exists(part):
                with open(part, "rb") as f:
                    for chunk in iter(lambda: f.read(1 << 20), b""):
                        sha.update(chunk)
                        have += len(chunk)

            s = socket.create_connection((info["ip"], info["port"]), timeout=10)
            if not owner_plain:
                try:
                    # Encrypted, and the peer must be the identity the room server vouched for.
                    s = secure_client_handshake(s, expected_fp=owner_fp)
                except ServerKeyMismatch:
                    raise HandshakeError("The peer's identity does not match what the room server reported - download blocked")
            s.settimeout(120)
            s.sendall(f"GET_FILE:{info['fid']}:{info['token']}:{have}\n".encode("utf-8"))

            buf = bytearray()
            while b"\n" not in buf:
                chunk = s.recv(4096)
                if not chunk:
                    raise OSError("The peer closed the connection before sending the file")
                buf.extend(chunk)
                if len(buf) > 8192:
                    raise OSError("Unexpected reply from peer")
            line, _, rest = bytes(buf).partition(b"\n")
            line = line.decode("utf-8", errors="replace")
            if not line.startswith("OK:"):
                raise OSError(line.split(":", 1)[1] if ":" in line else "The peer refused the download")
            size, offset = (int(x) for x in line[3:].split(":"))
            if offset != have:               # the owner's file is smaller than our unfinished part: start again
                sha, have = hashlib.sha256(), 0
            t["size"], t["done"], t["start_at"], t["started"] = size, have, have, time.time()

            trailer = b""
            with open(part, "ab" if have else "wb") as f:
                data = rest
                while True:
                    body = data[:size - have]
                    if body:
                        f.write(body)
                        sha.update(body)
                        have += len(body)
                        t["done"] = have
                    trailer += data[len(body):]
                    if have >= size and len(trailer) >= 64:
                        break
                    if t["cancel"]:
                        raise OSError("cancelled")
                    data = s.recv(65536)
                    TRAFFIC.pace(False, len(data))
                    if not data:
                        raise OSError(f"Connection lost at {human_size(have)} of {human_size(size)}. Press Retry to continue from there")
            if trailer[:64].decode("ascii", "replace") != sha.hexdigest():
                os.remove(part)
                raise OSError("The file did not match its checksum, so it was thrown away. Press Retry to download it again")
            os.replace(part, t["path"])
            t["state"] = "done"
            if not t.get("quiet"):
                self.event_queue.put(("chat", f"SYS_ALERT:** File '{t['name']}' downloaded, checked and saved to {t['path']} **"))
        except Exception as e:
            t["state"] = "cancelled" if t["cancel"] else "failed"
            t["error"] = str(e)
            if not t["cancel"] and not t.get("quiet"):
                self.event_queue.put(("chat", f"SYS_ALERT:** Download of '{t['name']}' failed: {e} **"))
        finally:
            if s is not None:
                try:
                    s.close()
                except OSError:
                    pass

    def open_transfers(self):
        self.open_files("transfers")

    def open_files(self, tab):
        """One window with two tabs: what is being sent and received, and what can be downloaded."""
        if self.hidden_by_eject:
            return
        if self.transfers_win and self.transfers_win.winfo_exists():
            self.transfers_win.lift()
            self._files_tab(tab)
            return
        win = self.transfers_win = self._popup("Files", "560x420")
        win.minsize(420, 260)
        self.transfer_rows = {}
        t = self.theme
        bar = ttk.Frame(win, padding=(12, 10, 12, 6))
        bar.pack(fill="x")
        win.tabs, win.pages = {}, {}
        for name, label in (("transfers", "Transfers"), ("available", "Available Files")):
            win.tabs[name] = ttk.Button(bar, text=label, command=lambda n=name: self._files_tab(n))
            win.tabs[name].pack(side="left", padx=(0, 4))
            win.pages[name] = ttk.Frame(win, padding=(12, 0, 12, 10))
        self.transfer_empty = ttk.Label(win.pages["transfers"], text="Nothing yet. Files you send or receive show up here.", style="Muted.TLabel")
        self.transfer_box = ttk.Frame(win.pages["transfers"])
        self.transfer_box.pack(fill="both", expand=True)

        page = win.pages["available"]
        scroll = ttk.Scrollbar(page)
        scroll.pack(side="right", fill="y")
        box = win.list = tk.Text(page, state="disabled", wrap="word", width=20, height=5, relief="flat", padx=10, pady=8, highlightthickness=0,
                                 cursor="arrow", spacing1=3, spacing3=3, font=self.chat_font, bg=t["chat_bg"], fg=t["chat_fg"], yscrollcommand=scroll.set)
        box.pack(side="left", fill="both", expand=True)
        scroll.configure(command=box.yview)
        for tag in ("muted", "url", "bold"):
            box.tag_configure(tag, **{o: self.chat_box.tag_cget(tag, o) for o in ("foreground", "underline", "font") if self.chat_box.tag_cget(tag, o)})
        box.tag_bind("link", "<Enter>", lambda e: box.configure(cursor="hand2"))
        box.tag_bind("link", "<Leave>", lambda e: box.configure(cursor="arrow"))
        box.bind("<ButtonRelease-1>", self._on_chat_click)
        win.drawn = None
        self._files_tab(tab)
        self._refresh_transfers(win)

    def _files_tab(self, tab):
        win = self.transfers_win
        win.tab = tab
        for name, page in win.pages.items():
            page.pack_forget()
            win.tabs[name].configure(style="Accent.TButton" if name == tab else "TButton")
        win.pages[tab].pack(fill="both", expand=True)
        win.asked = 0
        self._show_files()

    def _show_files(self):
        win = self.transfers_win
        if not (win and win.winfo_exists()) or win.tab != "available":
            return
        now = (self.connected, self.files)
        if win.drawn == now:
            return
        win.drawn = now
        box = win.list
        top = box.yview()[0]
        box.configure(state="normal")
        box.delete("1.0", "end")
        if not self.connected:
            box.insert("end", "Join a room to see its files.", "muted")
        elif not self.files:
            box.insert("end", "Nobody is sharing a file right now.", "muted")
        else:
            for f in self.files:
                action, label = ("unshare", "[Stop sharing]") if f["mine"] else ("download", "[Download]")
                name = ("bold",) if f["mine"] else ("bold", "link", f"act|download|{f['fid']}")
                box.insert("end", f["name"], name)
                box.insert("end", f"  {human_size(f['size'])}, from {'you' if f['mine'] else f['by']}" + (f" in {f['group']}" if f["group"] else "") + "  ", "muted")
                box.insert("end", label, ("url", "link", f"act|{action}|{f['fid']}"))
                if f["name"].lower().endswith(".mp3"):
                    box.insert("end", "  ")
                    box.insert("end", "[▶ Play / ■ Stop]", ("url", "link", f"act|song|{f['fid']}"))
                box.insert("end", "\n")
        box.configure(state="disabled")
        box.yview_moveto(top)

    def _dismiss_transfer(self, t):
        """Only takes it off the list. A downloaded file stays where it is."""
        if t in self.transfers and t["state"] != "active":
            self.transfers.remove(t)

    def _refresh_transfers(self, win):
        if win is not self.transfers_win or not win.winfo_exists():
            return
        if win.tab == "available" and time.time() - win.asked > 2:         # keep the list of files up to date
            win.asked = time.time()
            self._send("FILES_GET")
            self._show_files()
        shown = self.transfers[-5:]
        if shown:
            self.transfer_empty.pack_forget()
        elif not self.transfer_empty.winfo_manager():
            self.transfer_empty.pack(anchor="w", before=self.transfer_box)
        for key in [k for k in self.transfer_rows if not any(id(t) == k for t in shown)]:
            self.transfer_rows.pop(key)["frame"].destroy()
        for t in shown:
            row = self.transfer_rows.get(id(t))
            if row is None:
                fr = ttk.Frame(self.transfer_box)
                fr.pack(fill="x", pady=4)
                top = ttk.Frame(fr)
                top.pack(fill="x")
                ttk.Label(top, text=("⬇ " if t["dir"] == "down" else "⬆ ") + t["name"][:42]).pack(side="left")
                btn = ttk.Button(top, style="Small.TButton")
                btn.pack(side="right")
                bar = ttk.Progressbar(fr, maximum=1000)
                bar.pack(fill="x", pady=2)
                low = ttk.Frame(fr)
                low.pack(fill="x")
                away = ttk.Button(low, text="✕", width=3, style="Small.TButton", command=lambda t=t: self._dismiss_transfer(t))
                lbl = ttk.Label(low, style="Muted.TLabel", wraplength=440)
                lbl.pack(side="left")
                row = self.transfer_rows[id(t)] = {"frame": fr, "btn": btn, "bar": bar, "lbl": lbl, "away": away}
            done, size, state = t["done"], t["size"], t["state"]
            if state != "active" and not row["away"].winfo_manager():
                row["away"].pack(side="right", anchor="s")
            row["bar"]["value"] = 1000 if state == "done" else (1000 * done / size if size else 0)
            if state == "active":
                speed = max(0, done - t["start_at"]) / max(0.2, time.time() - t["started"])
                left = f", {int((size - done) / speed)}s left" if speed > 0 and size else ""
                row["lbl"]["text"] = f"{t['peer']}   {human_size(done)} of {human_size(size)}   {human_size(speed)}/s{left}"
                row["btn"].configure(text="Cancel", command=lambda t=t: t.update(cancel=True))
            elif state == "done":
                row["lbl"]["text"] = f"{t['peer']}   {human_size(size)}   Finished"
                if t["dir"] == "down":
                    row["btn"].configure(text="Open folder", command=lambda t=t: self._open_folder(t["path"]))
                else:
                    row["btn"].pack_forget()
            else:
                row["lbl"]["text"] = "Cancelled" if state == "cancelled" else f"Failed: {t['error']}"
                if t["dir"] == "down":
                    row["btn"].configure(text="Resume" if state == "cancelled" else "Retry", command=lambda t=t: self._retry_download(t))
                else:
                    row["btn"].pack_forget()
        win.after(300, lambda: self._refresh_transfers(win))

    def _retry_download(self, t):
        if t not in self.transfers:
            return
        if not self.connected:
            self._note("You need to be in the room to download this file.")
            return
        # The file may have a new number if its owner reconnected, so look it up by name.
        fid = t["fid"]
        for m in self.messages.values():
            f = m.get("file")
            if f and not f["gone"] and safe_filename(f["name"]) == t["name"]:
                fid = f["fid"]
        self.transfers.remove(t)
        self.retry_paths[fid] = t["path"]
        self._send(f"/download {fid}")

    def _open_folder(self, path):
        def work():
            wrong = show_in_file_manager(path)
            if wrong:
                self.event_queue.put(("chat", f"SYS_ALERT:** Could not open the folder: {wrong} **"))
        threading.Thread(target=work, daemon=True).start()          # the desktop may take a moment to answer

    def _pick(self, how, parent, title="", filetypes=(), initialfile="", defaultextension=""):
        """Ask for a file or folder with the system's own window. 'how' is the name of the function in tkinter.filedialog."""
        nothing = [] if how == "askopenfilenames" else ""
        options = {"parent": parent, "title": title}
        if how != "askdirectory":
            options.update(filetypes=filetypes, initialfile=initialfile, defaultextension=defaultextension)
        if not sys.platform.startswith("linux"):
            return getattr(filedialog, how)(**options)
        if self.picking:
            self._note("A file window is already open")
            return nothing
        types = []
        for label, patterns in filetypes:           # here .JPG is something else than .jpg
            each = ["*" if p == "*.*" else p for p in patterns.split()]
            types.append((label, list(dict.fromkeys(each + [p.upper() for p in each]))))
        start = next(d for d in (self.pick_folder, self.settings["download_dir"], os.path.expanduser("~"), "/") if d and os.path.isdir(d))
        wait = tk.Toplevel(parent)                  # never seen. It ends the waiting, also when LAN-Link hides or closes its windows
        wait.withdraw()
        stop, result = threading.Event(), []

        def work():
            try:
                result.append(pick_on_linux(how, title, types, start, initialfile, stop.is_set))
            except Exception:
                result.append(None)

        def look():
            if result or self.hidden_by_eject:
                wait.destroy()
            else:
                wait.after(80, look)
        self.picking = True
        try:
            threading.Thread(target=work, daemon=True).start()
            look()
            if not result:
                parent.wait_window(wait)
        except tk.TclError:
            return nothing                          # LAN-Link was closed meanwhile
        finally:
            self.picking = False
            stop.set()
        if not result or self.hidden_by_eject:
            return nothing
        paths = result[0]
        if paths is None:
            return getattr(filedialog, how)(**options) or nothing
        if not paths:
            return nothing
        path = paths[0]
        if how == "askdirectory" and not os.path.isdir(path):
            path = os.path.dirname(path)
        self.pick_folder = path if how == "askdirectory" else os.path.dirname(path)
        if how == "asksaveasfilename" and defaultextension and not os.path.splitext(path)[1]:
            path += defaultextension
            if os.path.exists(path) and not messagebox.askyesno(title, f"{os.path.basename(path)} is there already. Replace it?", parent=parent):
                return nothing
        return paths if how == "askopenfilenames" else path

    def send_message(self):
        msg = self._entry_text().strip()
        if not msg or not self.sock:
            return
        if not self.connected:
            self._note("Not connected right now. Your message is still in the box")
            return
        if len(msg) > MAX_MESSAGE_LEN:
            self._note(f"That message is too long ({len(msg)} of {MAX_MESSAGE_LEN} characters)")
            return

        if msg.startswith("/") and not (self.compose_mode and self.compose_mode[0] == "edit"):
            msg = " ".join(msg.split("\n"))
            cmd, _, arg = msg.partition(" ")
            sent = self._local_command(cmd.lower(), arg.strip()) or self._send(msg)
        else:
            data = {"text": msg}
            if self.compose_mode:
                data[self.compose_mode[0]] = self.compose_mode[1]
            sent = self._send("SAY:" + json.dumps(data))
        if not sent:
            return
        if not msg.lower().startswith(("/opme", "/op_password", "/config password")):   # keep passwords out of recall
            self.sent_history.append(msg)
            del self.sent_history[:-100]
        self.sent_pos = len(self.sent_history)
        # A command may already have put new text in the box, so only clear what was sent.
        if " ".join(self._entry_text().split()) == " ".join(msg.split()):
            self._set_entry("")
        if self.compose_mode and not msg.startswith("/"):
            self._cancel_compose()

    def _local_command(self, cmd, arg):
        """Commands that only concern this computer. Returns True when handled."""
        simple = {
            "/pause": self._pause_chat, "/unpause": self._unpause_chat, "/share": self.share_files,
            "/sharefolder": self.share_folder, "/transfers": self.open_transfers, "/board": self.open_board, "/live": self.start_live, "/popout": self.open_pop,
            "/save": self.save_chat, "/settings": self.open_settings,
            "/screenshot": self.take_screenshot, "/voice": self.start_voice, "/mic": self.open_microphones, "/camera": self.open_camera, "/addons": self.open_addons, "/system": self.toggle_system_chat, "/groups": self.open_groups,
            "/picture": self.send_picture_file, "/theme": self.open_theme_maker,
        }
        if cmd == "/todo" and not arg:
            self.root.after_idle(self.open_todo)
        elif cmd == "/schedule":
            self._schedule(arg)
        elif cmd in ("/ignore", "/unignore"):
            self._set_ignored(arg, cmd == "/ignore")
        elif cmd == "/call":
            self.root.after_idle(self.call, arg)
        elif cmd == "/dm":
            u = next((u for u in self.users if u["name"].lower() == arg.lstrip("@").lower() and u["uid"] != self.my_uid), None)
            if u:
                self.root.after_idle(self.open_dm, u["name"])
            else:
                self._note("Usage: /dm <another user who is online>")
        elif cmd in simple:
            self.root.after_idle(simple[cmd])
        elif cmd == "/ui":
            pick = {str(n): n for n in THEMES if n not in SECRET_THEMES}
            pick["mango"] = 5
            n = pick.get(arg.lower())
            if n:
                self.set_theme(n)
                self._note("Mango mode unlocked" if n == 5 else f"Switched to UI Mode {n} ({THEMES[n]['name']})")
            else:
                self._note("Usage: " + ", ".join(f"/ui {n} ({t['name']})" for n, t in THEMES.items() if n not in SECRET_THEMES))
        elif cmd == "/search":
            self.open_search(arg)
        elif cmd == "/ping":
            self.ping_sent = time.perf_counter()
            self._send("PING:user")
        elif cmd == "/remind":
            m = re.fullmatch(r"(\d{1,5})\s*([smh]?)\s+(.+)", arg)
            if m:
                secs = int(m.group(1)) * SECONDS_IN[m.group(2)]
                if secs > 86400:
                    self._note("Reminders can be at most 24 hours away")
                    return True
                text = m.group(3)
                self.root.after(secs * 1000, lambda: self._remind(text))
                self._note(f"I will remind you in {m.group(1)}{m.group(2) or 'm'}: {text}")
            else:
                self._note("Usage: /remind 10m check the oven   (s, m or h)")
        else:
            return False
        return True

    def _remind(self, text):
        self._note(f"⏰ Reminder: {text}")
        self._notify("Reminder", text, important=True)

    # ------------------------------------------------------------------
    #  Small windows: emoji, poll, settings, search
    # ------------------------------------------------------------------
    def open_emoji(self, entry=None):
        win = self._popup("Emoji")
        win.resizable(False, False)
        win.attributes("-topmost", self._popped_out() and self.settings["pop_top"])
        t = self.theme
        for i, e in enumerate(EMOJIS):
            tk.Button(win, text=e, font=("", 14), width=2, relief="flat", bg=t["bg"], fg=t["fg"],
                      activebackground=t["accent"], bd=0,
                      command=lambda e=e: entry.insert("insert", e) if entry and entry.winfo_exists() else
                      (self.msg_entry.insert("insert", e), self._resize_entry())
                      ).grid(row=i // 10, column=i % 10, padx=1, pady=1)
        near = entry or self.msg_entry
        win.update_idletasks()
        win.geometry(f"+{max(0, min(near.winfo_rootx(), win.winfo_screenwidth() - win.winfo_reqwidth() - 10))}+{max(0, near.winfo_rooty() - 330)}")

    def open_poll(self):
        win = self._popup("New poll")
        box = ttk.Frame(win, padding=14)
        box.pack(fill="both", expand=True)
        entries = []
        for i in range(7):
            ttk.Label(box, text="Question:" if i == 0 else f"Option {i}:").grid(row=i, column=0, sticky="w", pady=3)
            e = ttk.Entry(box, width=40)
            e.grid(row=i, column=1, pady=3, padx=(8, 0))
            entries.append(e)
        err = ttk.Label(box, style="Error.TLabel")
        err.grid(row=7, column=0, columnspan=2)

        def go():
            vals = [e.get().replace("|", "/").strip() for e in entries]
            opts = [v for v in vals[1:] if v]
            if not vals[0] or len(opts) < 2:
                err.configure(text="Enter a question and at least two options.")
                return
            self._send("/poll " + " | ".join([vals[0]] + opts))
            win.destroy()
        ttk.Button(box, text="Start poll", style="Accent.TButton", command=go).grid(row=8, column=1, sticky="e", pady=(8, 0))
        entries[0].focus_set()

    def open_settings(self):
        if self.settings_win and self.settings_win.winfo_exists():
            self.settings_win.lift()
            return
        win = self.settings_win = self._popup("LAN-Link settings")
        win.resizable(False, False)
        s = self.settings
        box = ttk.Frame(win, padding=16)
        box.pack(fill="both", expand=True)
        row = 0

        def add(label, widget):
            nonlocal row
            ttk.Label(box, text=label).grid(row=row, column=0, sticky="w", pady=4, padx=(0, 12))
            widget.grid(row=row, column=1, sticky="ew", pady=4)
            row += 1

        name = ttk.Entry(box)
        name.insert(0, s["username"])
        add("Usual username", name)
        choices = {t["name"]: n for n, t in THEMES.items() if n not in SECRET_THEMES or n == self.ui_mode}
        theme = ttk.Combobox(box, state="readonly", values=list(choices))
        theme.set(self.theme["name"])
        theme.bind("<<ComboboxSelected>>", lambda e: self.set_theme(choices[theme.get()]))      # show it, and keep it, straight away
        add("Look", theme)
        size = ttk.Spinbox(box, from_=7, to=24, width=6)
        size.set(s["font_size"])
        add("Chat text size", size)

        folder_row = ttk.Frame(box)
        folder = ttk.Entry(folder_row, width=34)
        folder.insert(0, s["download_dir"])
        folder.pack(side="left", fill="x", expand=True)

        def browse():
            d = self._pick("askdirectory", parent=win, title="Folder for downloads")
            if d:
                folder.delete(0, "end")
                folder.insert(0, d)
        ttk.Button(folder_row, text="Browse", style="Small.TButton", command=browse).pack(side="left", padx=(4, 0))
        add("Download folder (empty = ask)", folder_row)

        checks = {}
        for key, label in (("sound", "Play sounds"), ("popups", "Pop-up for private messages, replies and @mentions"),
                           ("popups_all", "Pop-up for every message"), ("send_typing", "Show others when I am typing"),
                           ("nudges", "Let people nudge me"),
                           ("system_chat", "Show system chat (who joined, left, was muted and so on)"),
                           ("auto_reconnect", "Reconnect when the connection drops"),
                           ("move_timer", "Games I create: a move may take 1 minute, or that player loses")):
            checks[key] = tk.BooleanVar(win, value=s[key])
            ttk.Checkbutton(box, text=label, variable=checks[key]).grid(row=row, column=0, columnspan=2, sticky="w", pady=2)
            row += 1

        if self.is_host and self.room_server and self.connected:
            win.console_btn = ttk.Button(box, text="Host Console...", style="SmallAccent.TButton", command=self.open_console)
            win.console_btn.grid(row=row, column=1, sticky="e", pady=6)
        ttk.Button(box, text="Choose microphone...", style="Small.TButton", command=self.open_microphones
                   ).grid(row=row, column=0, sticky="w", pady=6)
        row += 1
        modes = {"Live mic (always on)": "live", "Push to talk (hold a key)": "push"}
        talk_mode = ttk.Combobox(box, state="readonly", values=list(modes))
        talk_mode.set(next(k for k, v in modes.items() if v == s["talk_mode"]))
        add("Talking in a live", talk_mode)
        talk_key = [s["talk_key"]]
        talk_btn = ttk.Button(box, text=self._key_label(talk_key[0]) + "   (click to change)", style="Small.TButton")

        def catch(event=None):
            talk_btn.configure(text="Press the key you want...")
            talk_btn.focus_set()
            talk_btn.bind("<KeyPress>", caught)

        def caught(event):
            talk_btn.unbind("<KeyPress>")
            if event.keysym != "Escape":
                talk_key[0] = self._key_id(event)
                talk_mode.set(list(modes)[1])
            talk_btn.configure(text=self._key_label(talk_key[0]) + "   (click to change)")
            return "break"
        talk_btn.configure(command=catch)
        add("Push to talk key", talk_btn)
        ttk.Label(box, text="Best is a key you don't type with, such as F8 or right Ctrl.", style="Muted.TLabel").grid(row=row, column=1, sticky="w")
        row += 1
        win.ui = {"talk_mode": talk_mode, "talk_btn": talk_btn}
        key_box = ttk.Combobox(box, state="readonly", values=list(EJECT_KEYS))
        key_box.set(self.eject_key)
        add("Emergency eject key (tap twice)", key_box)
        levels = ["0 - Off", "1 - Minimize", "2 - Minimize and leave", "3 - Quit LAN-Link"]
        level = ttk.Combobox(box, state="readonly", values=levels)
        level.set(levels[self.eject_level])
        add("Emergency eject level", level)
        if not HAS_PYNPUT:
            ttk.Button(box, text="Make the eject and talk keys work in other windows...", style="Small.TButton",
                       command=lambda: self.open_addons("pynput")).grid(row=row, column=0, columnspan=2, sticky="w", pady=(0, 6))
            row += 1

        def save():
            if modes[talk_mode.get()] == "push" and {talk_key[0], talk_key[0].partition("_")[0]} & set(EJECT_KEYS[key_box.get()][1]):
                messagebox.showerror("Same key", "The push to talk key can't be the emergency eject key as well. Pick another one.", parent=win)
                return
            s["talk_mode"], s["talk_key"] = modes[talk_mode.get()], talk_key[0]
            self._talk_stop()
            s["username"] = clean_username(name.get())
            try:
                s["font_size"] = min(24, max(7, int(size.get())))
            except ValueError:
                pass
            s["download_dir"] = folder.get().strip()
            for key, var in checks.items():
                s[key] = bool(var.get())
            self._send_move_timer()
            self.eject_key = s["eject_key"] = key_box.get()
            self.eject_level = s["eject_level"] = int(level.get()[0])
            self._bind_eject_key(self.eject_key)
            for e in (self.host_username_entry, self.username_entry):
                if not e.get().strip():
                    e.insert(0, s["username"])
            look = choices[theme.get()]       # read before the window goes away
            win.destroy()
            self.set_theme(look)
        btns = ttk.Frame(box)
        btns.grid(row=row, column=0, columnspan=2, sticky="e", pady=(12, 0))
        ttk.Button(btns, text="Cancel", command=win.destroy).pack(side="left", padx=6)
        ttk.Button(btns, text="Save", style="Accent.TButton", command=save).pack(side="left")
        win.ui["save"] = save

    def open_search(self, text=None):
        if not self.chat_frame.winfo_ismapped():
            return
        self.search_bar.pack(fill="x")
        if text:
            self.search_var.set(text)
        self._run_search()
        self.search_entry.focus_set()

    def close_search(self):
        self.search_bar.pack_forget()
        self.top_bars.configure(height=1)
        self.chat_box.tag_remove("found", "1.0", "end")
        self.search_hits = []
        self.msg_entry.focus_set()

    def _run_search(self):
        self.chat_box.tag_remove("found", "1.0", "end")
        self.search_hits = []
        query = self.search_var.get()
        if query:
            # Done in Python because Tk's own case-insensitive search can crash on emoji.
            find = re.compile(re.escape(query), re.IGNORECASE)
            for no, line in enumerate(self.chat_box.get("1.0", "end-1c").split("\n"), 1):
                for m in find.finditer(line):
                    self.search_hits.append((f"{no}.{self._columns(line[:m.start()])}", f"{no}.{self._columns(line[:m.end()])}"))
        self.search_pos = len(self.search_hits)
        self.search_count_var.set("" if self.search_hits or not query else "Not found")
        if self.search_hits:
            self._step_search(-1)

    def _columns(self, text):
        """How many columns Tk counts for text (on Windows an emoji can count as two)."""
        if self.emoji_columns == 1:
            return len(text)
        return len(text.encode("utf-16-le", "surrogatepass")) // 2

    def _step_search(self, step):
        if not self.search_hits:
            return
        self.search_pos = (self.search_pos + step) % len(self.search_hits)
        pos, end = self.search_hits[self.search_pos]
        self.chat_box.tag_remove("found", "1.0", "end")
        self.chat_box.tag_add("found", pos, end)
        self.chat_box.see(pos)
        self.search_count_var.set(f"{self.search_pos + 1} of {len(self.search_hits)}")

    # ------------------------------------------------------------------
    #  Whiteboard
    # ------------------------------------------------------------------
    BOARD_SIZE = (800, 560)

    BOARD_FONT = "Arial"

    def open_board(self, which="all"):
        """Two whiteboards in one window: everyone's, and one that only you can see."""
        if self.board and self.board.winfo_exists():
            self.board.lift()
            self._board_show(which)
            return
        if not self.connected or self.hidden_by_eject:
            return
        win = self.board = self._popup("Whiteboard")
        win.resizable(False, False)
        t = self.theme
        tabs = ttk.Frame(win, padding=(8, 8, 8, 0))
        tabs.pack(fill="x")
        win.tabs = {w: ttk.Button(tabs, text=text, command=lambda w=w: self._board_show(w))
                    for w, text in (("all", "Everyone's board"), ("me", "My board (only I can see it)"))}
        for b in win.tabs.values():
            b.pack(side="left", padx=(0, 6))
        win.share = ttk.Button(tabs, text="Send a picture of it", style="Small.TButton", command=self._board_share)
        win.share.pack(side="right")
        bar = ttk.Frame(win, padding=6)
        bar.pack(fill="x")
        self.pen = {"c": "#1F2430", "w": 4, "tool": "pen"}
        for c in ("#1F2430", "#E03131", "#F08C00", "#F2C200", "#2F9E44", "#1971C2", "#9C36B5", "#E64980"):
            tk.Button(bar, bg=c, activebackground=c, width=1, relief="flat", bd=0, highlightthickness=1,
                      highlightbackground=t["muted"], command=lambda c=c: self._board_colour(c)).pack(side="left", padx=2)
        win.tools = {}
        for tool, text in (("pen", "Pen"), ("text", "Text"), ("erase", "Eraser")):
            win.tools[tool] = ttk.Button(bar, text=text, width=7, command=lambda tool=tool: self._board_tool(tool))
            win.tools[tool].pack(side="left", padx=(8 if tool == "pen" else 2, 0))
        ttk.Label(bar, text="Size").pack(side="left", padx=(10, 0))
        width = win.width = ttk.Scale(bar, from_=1, to=30, value=4, command=self._board_size)
        width.pack(side="left", padx=6)
        line = ttk.Frame(win, padding=(0, 0, 8, 4))
        line.pack(fill="x")
        win.clear = ttk.Button(line, style="Small.TButton", command=self._board_clear)
        self.board_label = ttk.Label(line, font=("", 12, "bold"), padding=(10, 2, 10, 4))
        self.board_label.pack(side="left")
        w, h = self.BOARD_SIZE
        cv = self.board_canvas = tk.Canvas(win, width=w, height=h, bg="#FFFFFF", highlightthickness=0)
        cv.pack()
        cv.bind("<Button-1>", self._board_down)
        cv.bind("<B1-Motion>", self._board_move)
        cv.bind("<ButtonRelease-1>", self._board_up)
        self.board_stroke, self.board_drag, self.board_edit = [], None, None
        self.board_mode = which
        self._board_tool("pen")
        self._board_show(which)
        self._send("DRAW_SYNC")

    def _board_open(self):
        return self.board_canvas is not None and self.board_canvas.winfo_exists()

    def _board_show(self, which):
        self._board_commit()
        self._board_flush(False)
        self.board_mode = which
        win = self.board
        for w, b in win.tabs.items():
            b.configure(style="Accent.TButton" if w == which else "TButton")
        if which == "me" or self._can("moderate"):
            win.clear.configure(text="Clear my board" if which == "me" else "Clear for everyone")
            win.clear.pack(side="right")
        else:
            win.clear.pack_forget()
        self._board_paint()
        self._show_countdowns()

    def _board_paint(self):
        self.board_canvas.delete("all")
        items = self.board_items[self.board_mode]
        for d in items["strokes"]:
            self._draw_stroke(d)
        for d in items["texts"].values():
            self._board_draw_text(d)

    def _board_tool(self, tool):
        self._board_commit()
        self.pen["tool"] = tool
        for name, b in self.board.tools.items():
            b.configure(style="Accent.TButton" if name == tool else "TButton")
        self.board_canvas.configure(cursor={"pen": "pencil", "text": "xterm", "erase": "dotbox"}[tool])
        self._show_countdowns()

    def _board_colour(self, colour):
        self.pen["c"] = colour
        if self.board_edit:
            self.board_edit["box"].configure(fg=colour, insertbackground=colour)
        elif self.pen["tool"] == "erase":
            self._board_tool("pen")

    def _board_size(self, value):
        self.pen["w"] = int(float(value))
        if getattr(self, "board_edit", None):
            self.board_edit["box"].configure(font=(self.BOARD_FONT, -self._text_size()))

    def _text_size(self):
        return 12 + 2 * self.pen["w"]

    def _board_hint(self):
        """The line above the drawing, when draw and guess has nothing to say."""
        if self.pen["tool"] == "text":
            return "Click where the text should go. Click a text to change it, or drag it"
        if self.board_mode == "all" and not self._can("board"):
            return "The whiteboard is turned off" if self._board_off() else "You can look, but you are not allowed to draw here"
        return "Only you can see this board" if self.board_mode == "me" else "Draw together. Start a game with /sketch"

    def _board_hint_all(self):
        return "The whiteboard is turned off" if self._board_off() else "You are not allowed to use the whiteboard"

    def _board_locked(self, text=False):
        """During draw and guess only the artist draws on everyone's board, and nobody writes."""
        g = self.sketch
        if self.board_mode != "all":
            return False
        return (text or not (g["you_draw"] and g["phase"] == "draw")) if g else not self._can("board")

    def _board_off(self):
        """The host may always draw, unless the whiteboard is off for everybody."""
        host = next((u for u in self.users if u["host"]), None)
        return bool(host) and "board" not in host.get("can", ("board",))

    def _board_clear(self):
        if self.board_mode == "all":
            self._send("/clear_board")
        elif messagebox.askyesno("Clear my board", "Clear your own board?", parent=self.board):
            self.board_items["me"] = {"strokes": [], "texts": {}}
            self._board_paint()

    # Drawing with the mouse
    def _board_down(self, e):
        if self.pen["tool"] == "text":
            self._board_text_down(e)
        else:
            self._board_point(e)

    def _board_move(self, e):
        if self.pen["tool"] != "text":
            self._board_point(e)
        elif self.board_drag:
            d = self.board_drag
            if abs(e.x - d["x"]) + abs(e.y - d["y"]) > 4:
                d["moved"] = True
            if d["moved"]:
                self.board_canvas.move(f"t|{d['id']}", e.x - d["at"][0], e.y - d["at"][1])
                d["at"] = (e.x, e.y)

    def _board_up(self, e):
        if self.pen["tool"] != "text":
            self._board_flush(False)
            return
        drag, self.board_drag = self.board_drag, None
        text = drag and self.board_items[self.board_mode]["texts"].get(drag["id"])
        if not text:
            return
        if drag["moved"]:
            w, h = self.BOARD_SIZE
            self._board_text(dict(text, x=min(990, max(0, text["x"] + round((drag["at"][0] - drag["x"]) * 1000 / w))),
                                  y=min(980, max(0, text["y"] + round((drag["at"][1] - drag["y"]) * 1000 / h)))))
        else:
            self._board_write(text)

    def _board_point(self, e):
        if self._board_locked():
            return
        w, h = self.BOARD_SIZE
        stroke = self.board_stroke
        p = [min(1000, max(0, round(e.x * 1000 / w))), min(1000, max(0, round(e.y * 1000 / h)))]
        if stroke and stroke[-1] == p:
            return
        stroke.append(p)
        self._draw_stroke(self._board_pen(stroke[-2:]))
        if len(stroke) >= 12:
            self._board_flush(True)

    def _board_pen(self, points):
        rub = self.pen["tool"] == "erase"
        return {"p": points, "c": "#FFFFFF" if rub else self.pen["c"], "w": min(60, self.pen["w"] * 2 + 20) if rub else self.pen["w"]}

    def _board_flush(self, keep_last):
        stroke = self.board_stroke
        if stroke:
            d = self._board_pen(list(stroke))
            self.board_items[self.board_mode]["strokes"].append(d)
            if self.board_mode == "all":
                self._send("DRAW:" + json.dumps(d))
            stroke[:] = stroke[-1:] if keep_last else []

    def _draw_stroke(self, d):
        if not self._board_open():
            return
        cv = self.board_canvas
        w, h = self.BOARD_SIZE
        pts = [(x * w / 1000, y * h / 1000) for x, y in d["p"]]
        if len(pts) == 1:
            (x, y), r = pts[0], d["w"] / 2
            cv.create_oval(x - r, y - r, x + r, y + r, fill=d["c"], outline=d["c"])
        else:
            cv.create_line(*[v for p in pts for v in p], fill=d["c"], width=d["w"], capstyle="round", joinstyle="round")
        if self.board_items[self.board_mode]["texts"]:
            cv.tag_raise("text")          # writing stays on top of the drawing

    # Text
    def _board_draw_text(self, d):
        w, h = self.BOARD_SIZE
        self.board_canvas.delete(f"t|{d['id']}")
        self.board_canvas.create_text(d["x"] * w / 1000, d["y"] * h / 1000, text=d["text"], anchor="nw", fill=d["c"],
                                      font=(self.BOARD_FONT, -d["s"]), tags=("text", f"t|{d['id']}"))

    def _board_text(self, d, which=None):
        """Add, change or (without words) remove a text. which: the board it came in for, None when I made it."""
        mine, which = which is None, which or self.board_mode
        texts = self.board_items[which]["texts"]
        if d["text"]:
            texts[d["id"]] = d
        else:
            texts.pop(d["id"], None)
        if self._board_open() and which == self.board_mode:
            if d["text"]:
                self._board_draw_text(d)
            else:
                self.board_canvas.delete(f"t|{d['id']}")
        if mine and which == "all":
            self._send("BTEXT:" + json.dumps(d))

    def _board_text_down(self, e):
        if self.board_edit:
            self._board_commit()        # a click next to the text means it is finished
            return
        if self._board_locked(True):
            self._note("Nobody can write on the whiteboard during draw and guess" if self.sketch else self._board_hint_all())
            return
        cv = self.board_canvas
        for item in reversed(cv.find_overlapping(e.x - 2, e.y - 2, e.x + 2, e.y + 2)):
            for tag in cv.gettags(item):
                if tag.startswith("t|"):
                    self.board_drag = {"id": tag[2:], "x": e.x, "y": e.y, "at": (e.x, e.y), "moved": False}
                    return
        w, h = self.BOARD_SIZE
        self._board_write({"id": secrets.token_hex(6), "x": min(990, round(e.x * 1000 / w)), "y": min(980, max(0, round((e.y - self._text_size() / 2) * 1000 / h))),
                           "s": self._text_size(), "c": self.pen["c"], "text": ""})

    def _board_write(self, d):
        """Open the little editor on the board itself."""
        cv, (w, h) = self.board_canvas, self.BOARD_SIZE
        if d["text"]:
            self.pen["c"] = d["c"]
            self.board.width.set((d["s"] - 12) / 2)
            cv.itemconfigure(f"t|{d['id']}", state="hidden")
        box = tk.Text(cv, width=max(6, max(map(len, d["text"].split("\n"))) + 2), height=d["text"].count("\n") + 1, font=(self.BOARD_FONT, -d["s"]),
                      fg=d["c"], insertbackground=d["c"], bg="#FFFBE6", relief="solid", bd=1, padx=2, pady=0, highlightthickness=0, wrap="none", undo=True)
        box.insert("1.0", d["text"])
        item = cv.create_window(d["x"] * w / 1000 - 3, d["y"] * h / 1000 - 1, window=box, anchor="nw")
        self.board_edit = {"box": box, "item": item, "d": d}

        def fit(event=None):
            lines = box.get("1.0", "end-1c").split("\n")
            box.configure(width=max(6, max(map(len, lines)) + 2), height=len(lines))

        def finish(event):
            if not event.state & 1:             # Shift+Enter starts a new line
                self._board_commit()
                return "break"
        box.bind("<Return>", finish)
        box.bind("<Escape>", lambda e: self._board_commit(False))
        box.bind("<KeyRelease>", fit)
        box.focus_set()

    def _board_commit(self, keep=True):
        """Close the editor and put the text on the board."""
        edit, self.board_edit = getattr(self, "board_edit", None), None
        if not edit or not self._board_open():
            return
        d, text = edit["d"], edit["box"].get("1.0", "end-1c").rstrip()[:500]
        self.board_canvas.delete(edit["item"])
        edit["box"].destroy()
        self.board_canvas.itemconfigure(f"t|{d['id']}", state="normal")
        if keep and (text or d["text"]) and not self._board_locked(True):
            self._board_text(dict(d, text=text, c=self.pen["c"], s=self._text_size()))

    # A picture of the board in the chat
    def _board_share(self):
        self._board_commit()
        self._board_flush(False)
        if not self._can("pictures"):
            self._note("The host has not allowed you to send pictures")
            return
        if not self.groups:
            self._board_picture(None)
            return
        menu = self._menu()
        menu.add_command(label="Send to the room", command=lambda: self._board_picture(None))
        for g in self.groups.values():
            menu.add_command(label=f"Send to {g['name']}", command=lambda gc=g["gid"]: self._board_picture(gc))
        b = self.board.share
        menu.tk_popup(b.winfo_rootx(), b.winfo_rooty() + b.winfo_height())

    def _board_picture(self, gc):
        try:
            from PIL import Image, ImageDraw, ImageFont
        except ImportError:
            if messagebox.askyesno("This needs an add-on", "Sending a picture of the whiteboard needs a free add-on (Pillow). Install it now?",
                                   parent=self.board or self.root):
                self.open_addons("pillow")
            return
        w, h = (2 * v for v in self.BOARD_SIZE)
        img = Image.new("RGB", (w, h), "#FFFFFF")
        pen, fonts = ImageDraw.Draw(img), {}

        def font(size):
            for name in ("arial.ttf", "Arial.ttf", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"):
                try:
                    return ImageFont.truetype(name, size)
                except OSError:
                    pass
            try:
                return ImageFont.load_default(size)
            except TypeError:          # an old Pillow
                return ImageFont.load_default()
        for d in self.board_items[self.board_mode]["strokes"]:
            pts, r = [(x * w / 1000, y * h / 1000) for x, y in d["p"]], d["w"]
            if len(pts) > 1:
                pen.line(pts, fill=d["c"], width=2 * r)
            for x, y in pts:
                pen.ellipse((x - r, y - r, x + r, y + r), fill=d["c"])
        for d in self.board_items[self.board_mode]["texts"].values():
            f = fonts.setdefault(d["s"], None) or font(2 * d["s"])
            fonts[d["s"]] = f
            for i, line in enumerate(d["text"].split("\n")):
                pen.text((d["x"] * w / 1000, d["y"] * h / 1000 + i * d["s"] * 2.3), line, fill=d["c"], font=f)
        self._confirm_picture(img, gc)

    # ------------------------------------------------------------------
    #  Tic-tac-toe
    # ------------------------------------------------------------------
    def _update_game(self, g):
        gid = g["gid"]
        ui = self.games.get(gid)
        if ui is None or not ui["win"].winfo_exists():
            if g["over"] or self.hidden_by_eject:
                self.games.pop(gid, None)
                return
            c4 = g["kind"] == "c4"
            win = self._popup(GAME_NAMES[g["kind"]])
            win.resizable(False, False)
            t = self.theme
            lbl = ttk.Label(win, font=("", 11, "bold"), padding=10)
            lbl.pack()
            clock = ttk.Label(win, font=("", 11, "bold"))
            clock.pack(pady=(0, 6))
            grid = ttk.Frame(win, padding=(14, 0, 14, 14))
            grid.pack()
            cells = []
            for i in range(42 if c4 else 9):
                b = tk.Button(grid, text=" ", width=2 if c4 else 3, font=("", 18 if c4 else 26, "bold"), bg=t["field"], fg=t["fg"], relief="flat",
                              activebackground=t["panel"], disabledforeground=t["fg"],
                              command=lambda i=i: self._send(f"/ttt_move {gid} {i % 7 if c4 else i}"))
                b.grid(row=i // (7 if c4 else 3), column=i % (7 if c4 else 3), padx=3, pady=3)
                cells.append(b)
            ui = self.games[gid] = {"win": win, "lbl": lbl, "cells": cells, "clock": clock}

            def closed():
                if self.games.pop(gid, None):
                    self._send(f"/ttt_quit {gid}")
                win.destroy()
            win.protocol("WM_DELETE_WINDOW", closed)
        for b, mark in zip(ui["cells"], g["board"]):
            b.configure(text="●" if g["kind"] == "c4" and mark != " " else mark, fg=self.theme["info"] if mark == "X" else self.theme["leave"],
                        disabledforeground=self.theme["info"] if mark == "X" else self.theme["leave"],
                        state="disabled" if g["over"] or mark != " " else "normal")
        over = g["over"]
        text = {None: "Your turn" if g["turn"] == g["you"] else "Waiting for the other player", "draw": "It's a draw!",
                "left": "The game was ended"}.get(over) or ("You win! 🎉" if over == g["you"] else "You lost this one")
        if g["late"]:
            text += "\nThe other player ran out of time" if over == g["you"] else "\nYou ran out of time"
        ui["state"] = {"over": over, "my_turn": g["turn"] == g["you"], "ends": None if g["left"] is None else time.time() + g["left"]}
        self._show_clock(ui)
        first, second = ("blue", "red") if g["kind"] == "c4" else ("X", "O")
        ui["lbl"].configure(text=f"{g['x']} ({first}) vs {g['o']} ({second})\n{text}", justify="center")
        if over:
            self.games.pop(gid, None)

    def request_who(self):
        if self.connected and self.sock:
            try:
                self.sock.sendall(b"/who\n")
            except OSError:
                pass

    def leave_room(self):
        self._close_popups()
        self._send("/quit")
        self.connected = False
        self._reset_to_home()

    def _close_socket(self):
        if self.sock:
            try:
                self.sock.close()
            except OSError:
                pass
            self.sock = None

        self.chat_paused = False
        self.paused_buffer = []
        self._cancel_compose()
        self._set_entry("")
        self.close_search()
        self._clear_chat_screen()
        self._handle_event("pin", None)
        self._handle_event("timer", None)
        self._live_off()
        self.live, self.live_heard, self.live_mics, self.lives = None, {}, {}, {}
        self._stop_ring()
        self.hub.update([])
        self.board_items["all"] = {"strokes": [], "texts": {}}
        self.sketch = None
        self.todos = []
        self.dms = {}
        self.dm_windows = {}
        self.ignored = set()
        self.voice_files = {}
        self.voice_wanted = None
        self.song_files, self.song_playing, self.song_wanted, self.song_loading = {}, None, None, set()
        self.warns = {}
        self.users = []
        self.files = []
        self._show_users()
        self.groups, self.group_logs, self.group_unread, self.group_msgs = {}, {}, {}, {}
        self.group_open = self.group_wanted = None
        self._show_groups()
        self.typing = {}
        self.last_join = None
        self.resume_token = ""
        self.reconnect_tries = 0
        self.join_status_var.set("")
        self.host_status_var.set("")
        self.confirm_join_btn.configure(state="normal")
        self.start_hosting_btn.configure(state="normal")
        self.selected_room = None
        self.my_shared_files = {}
        self.pending_shares.clear()
        self.retry_paths.clear()

    def _on_close(self):
        if self.root.state() == "normal":
            self.settings["geometry"] = f"{self.root.winfo_width()}x{self.root.winfo_height()}"
        self.settings.save()
        try:
            if self.global_listener:
                self.global_listener.stop()
        except Exception:
            pass
        self._close_popups()
        self.root.withdraw()
        self.connected = False
        if self.sock:
            try:
                self.sock.close()
            except OSError:
                pass
        if self.room_server:
            self.room_server.stop()
        try:
            self.file_server_socket.close()
        except OSError:
            pass
        for d in self.temp_files:
            shutil.rmtree(d, ignore_errors=True)
        for job in self.root.tk.splitlist(self.root.tk.call("after", "info")):       # or Thonny shows errors about timers
            self.root.tk.call("after", "cancel", job)
        self.root.destroy()

def _show_startup_problem(root, text):
    """Show why LAN-Link couldn't start inside the window itself (and in the terminal)."""
    try:
        sys.__stderr__.write("\nLAN-Link could not start:\n" + text + "\n")
    except Exception:
        pass
    for w in root.winfo_children():
        w.destroy()
    root.title("LAN-Link - could not start")
    root.geometry("640x380")
    box = scrolledtext.ScrolledText(root, wrap="word", height=14)
    box.insert("1.0", "LAN-Link could not start.\n\n" + text)
    box.configure(state="disabled")
    box.pack(fill="both", expand=True, padx=10, pady=(10, 5))
    ttk.Button(root, text="Close", command=root.destroy).pack(pady=(0, 10))
    root.mainloop()


def main():
    root = tk.Tk()
    if not HAS_CRYPTO:
        print("LAN-Link: the 'cryptography' module is not installed, so encrypted rooms are "
              "unavailable (you can still host and join unencrypted rooms).", file=sys.stderr)
    try:
        app = ChatApp(root)
    except Exception:
        _show_startup_problem(root, "An error happened while building the window:\n\n" + traceback.format_exc())
        sys.exit(1)
    root.mainloop()

if __name__ == "__main__":
    main()

# ==========================================
# LAN-Link V3.6.14
# License: Daniel Cave Personal-Use License (DPUL-1.0)
# Copyright (c) 2026 Daniel Cave
# Personal, private, non-commercial use only.
# No redistribution, modifications, or public use allowed.
# ==========================================
