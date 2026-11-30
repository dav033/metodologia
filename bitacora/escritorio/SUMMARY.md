# escritorio — Summary

_Rewritten (not appended) whenever the state changes. Keep it under ~60 lines._

## Purpose
_What this project is and who it is for._
Last confirmed with owner: YYYY-MM-DD (set only after the owner confirms; otherwise write `not yet confirmed`).

## Current state
Lid close now suspends on battery, AC and dock (loaded logind policy). Waybar is always visible with reserved space and supervised by its systemd user service; SIGUSR2 reloads instead of hiding. A native MPRIS/libplayerctl crash is isolated through a separate playerctl polling module. Workspaces 1–5 persist, and returning from remote mode moves workspaces to the internal panel and removes the unused moonlight output. Eight regression checks, live reload and controlled crash recovery passed; physical lid-close suspend/resume remains for the owner to verify. Backups: `~/.local/state/desktop-repair/20261025-213751/`.

Personal Arch/Hyprland desktop configuration. Super+B opens a wallpaper selector with direct-to-trash removal, rotation pause/resume, and 15/30/60/120-minute choices. After deleting, the selector keeps its list position for continued cleanup. New images still apply automatically. Super alone opens the Super+Space launcher; Print and Super+Shift+S save screenshots in `~/images/Screenshots` and copy them to the clipboard. Alt+1/Alt+2 are registered for next/previous Firefox tabs when Firefox is focused. A custom grave-key image-saving extension and secure local receiver are prepared. AMO accepted version 1.0.0 as a self-distributed add-on (0 validation errors, 1 warning); the version is awaiting review and signing. The signed XPI and manual installation in personal Firefox remain pending.

Google Drive MCP `workspace-mcp==1.29.0` runs as a user service at `127.0.0.1:8000/mcp` and is registered in Codex, Claude Code, and Gemini CLI. OAuth is for `david.theran03@gmail.com`, External/Testing, with full Drive tools and local-path access disabled. The bilingual homepage and privacy policy are published on Vercel at https://local-file-manager-three.vercel.app/ and /privacy.html; the Vercel hostname is not a domain verified as David's. A free DNS-controlled subdomain is still needed for Google Search Console ownership verification. No DuckDNS account/domain has been created; its GitHub sign-in would share profile details with the provider, and the isolated Google Cloud sign-in is currently rejected. Testing refresh tokens expire after seven days; P-003 tracks the pending transition.

The Super launcher has an Energy tab for existing profiles, screen controls, configurable idle timeout, and scheduled suspension. Its former left illustration is now a profile/CPU/RAM/root-disk/NVIDIA/Intel status dashboard sampled when the launcher opens. Rofi uses opaque dark surfaces, brighter secondary text, a stronger selection highlight, and larger type so controls remain legible over light wallpapers.

Celluloid 0.30 backed by mpv 0.42 is the native default player for MKV, MP4, AVI and WebM. It successfully plays the 1080p multi-subtitle Toradora files with VA-API hardware decoding; `[`/`]` adjust speed by 10%, `{`/`}` halve/double it, and Backspace restores 1×. PotPlayer's launcher, desktop entry, installer directory and dedicated Wine prefix were moved to trash. A complete 489-package Arch update succeeded, including kernel, firmware, drivers and Hyprland; reboot before expecting those components to be active. The update also requires rebuilding the local hyprexpo and hyprlock-pin add-ons (P-004).

## Active focus
- P-004: Rebuild local hyprexpo and hyprlock-pin after the Hyprland update.
- P-003: Verify a DNS-controlled free domain, apply it to the public pages, then move Google Drive OAuth from Testing to Production.

## Top pending (see PENDING.md)
- P-004: Rebuild local hyprexpo and hyprlock-pin after the Hyprland update.
- P-003: Verify a DNS-controlled free domain, apply it to the public pages, then move Google Drive OAuth from Testing to Production.
- P-001: Spot-check Alt+1/Alt+2 in Firefox during normal use.
- P-002: Download the signed custom grave-key image-saving extension after AMO review, then install it manually.

## Recent decisions (see DECISIONS.md)
- Energy controls reuse the existing profile and headless-panel wrappers; the left Rofi panel shows an escaped hardware snapshot on open.
- Wallpaper deletion is immediate but recoverable through desktop trash; scheduled rotation defaults to enabled/30 minutes, with current live preference paused/30 minutes.
- Firefox stable requires Mozilla signing for permanent installation; the extension obtains its receiver token through an ID-restricted native messaging host instead of embedding the secret in its package.
- Google Drive OAuth remains External/Testing until genuine public homepage/privacy URLs on a verified domain are available; the current refresh token expires after seven days.

## Known issues
- The focused Firefox Alt+1/Alt+2 behavior is implemented and loaded, but its final tab-switch effect was not verified in an isolated test window.

_Last updated: 2026-11-22_
