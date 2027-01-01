# Changelog

<!-- cspell:ignore httptools pycparser -->

All notable changes to this project will be documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.7.2] - 2027-01-01

### Fixed

- Refresh frontend libraries with upstream security fixes.
- Refresh the container base image. Pull the new image to receive it.

## [1.7.1] - 2026-12-10

### Fixed

- Update the container base to include Debian APT and OpenSSL fixes. Pull the new image to receive them.
- Refresh the frontend lint dependency that handles Windows command arguments.

## [1.7.0] - 2026-11-24

### Fixed

- Skip empty archived-DVR cleanup and apply real deletions without restarting the core.

## [1.6.9] - 2026-11-24

### Fixed

- Give the DVR time to reconnect after a core restart before sending a carried-over outage warning. Real outages and their recovery alerts are still reported.

## [1.6.8] - 2026-11-22

### Fixed

- Link DVR outage and recovery alerts to their notification delivery records.

### Changed

- Hold release notes until the live update feeds and registry images pass verification.

## [1.6.7] - 2026-11-21

### Fixed

- Update the frontend lint dependencies to use the fixed minimatch release.

### Changed

- Update the dashboard chart and icon libraries.
- Refresh Python validation, storage, upload, and time-zone dependencies. If your container uses the legacy app-only updater, pull the new image to get the Python updates.

## [1.6.6] - 2026-11-16

### Fixed

- Update OAuthLib and OpenTelemetry dependencies to include upstream security fixes. Supported protocol-4 images install the refreshed Python packages with the signed runtime update.

### Changed

- Refresh compatible dashboard dependencies, including Next.js and React Hook Form.
- Keep the existing Python, notification providers, settings and update rollback behavior. Containers using the legacy app-only updater retain their image-owned Python packages; recreate the container with the new image to receive those dependency fixes.

## [1.6.5] - 2026-11-01

### Changed

- Improve dashboard layout, mobile navigation, status colors, Update Center summaries and interface wording across the app. This update installs from **Settings > Updates** without recreating the container.
- Start the dashboard with a one-line health summary, such as "Monitoring healthy · 1 DVR connected", or the most serious problem when something needs attention. On phones the four summary tiles sit in a 2x2 grid.
- Put what is on first. Home now opens on phones with the four summary tiles, then a **Now** list of live streams and active recordings when something is on, then upcoming recordings.
- Make the health summary say the worst thing that is true, with how many other problems sit behind it and one button to the next step. It now covers stopped or stale monitoring, and no longer names the version.
- Point to **Set up notifications** in the health summary when no notification service is set up.
- Show disk space as what is left, such as "116 GB left · warns at 186 GB", with marks on the bar where alerts start. Show uptime as days and hours or hours and minutes, without seconds.
- Replace "Last updated" with how old the data is, such as "Updated 2 min ago" or "Last good data 12 min ago". The 30-second refresh no longer makes the page or the **Refresh** button flicker.
- Keep Home open behind other tabs, so coming back keeps your place. Each tab starts at its top, and tapping the tab you are on scrolls back up. Home reads nothing while it is out of view.
- Show activity and recording rows as the show, then the device or result and the time. Show artwork only when there is artwork, and show bad or missing dates as a dash or "Time unknown".
- Show five rows of Recent Activity and Upcoming Recordings on phones and tablets instead of a small scrolling box, with **Open Watch History** below the first and **Show all** below the second.
- Show the 24-hour timeline as one sentence and three simple lanes for Live TV, VOD and Recordings. The chart's show and hide toggles are gone, because every lane now shows at once.
- Keep Home in place while it loads, with placeholders the same size as the content. A new activity row settles in once when a refresh brings it.
- Open disk and uptime details in a sheet on phones and tablets, so the tile stays put and the page does not shift.
- Open Diagnostics, Help & Feedback and About from a bottom sheet under the **More** tab on phones.
- Close sheets by swiping down, with a flick or a long drag. A sheet holding an unsent report or request springs back and keeps your draft.
- Slide sheets up from the bottom and back down the same way, with their content still showing as they leave. A sheet closed while it is opening turns around from where it is.
- Open dialogs from the center without drifting, and open menus from the button you tapped. Healthy status no longer pulses.
- Put filters on phones behind short pills that open one sheet. Notification Log hides its filters until there is something to filter, and Watch History hides paging when there is one page.
- Show long show, channel and program names on two lines with the full name in the detail view.
- Show notification routing as stacked cards with full-width switches on phones, and line up the Notification Log date filters.
- Highlight rows and tabs the moment you press them, keep buttons from selecting their own text, and keep the page from zooming when you tap a field on an iPhone.
- Arrange Home for tablets and for phones on their side, and make the sign-in form work with password managers and the keyboard's Go key.
- Give every screen three clear surface levels in light and dark, one set of corner sizes and one thin line for borders and dividers. The header, tab bar and save bar are now solid, so page text no longer shows through them. Cards have a clear edge in light, selected tabs sit above their track in both themes, and the save bar reads as its own layer.
- Use color for status only. Green, amber and red mean the same thing on every screen, while routine activity, summary tile icons and notification provider rows stay neutral. A disk warning now looks the same on Home and in Diagnostics.
- Keep healthy states quiet. A healthy summary is a dot and one line of text, and Status shows **Running** and **Connected** as plain words.
- Flatten Settings into plain cards. Notification providers and alerts each sit in one list, and field labels are no longer in capitals.
- Say "No sign-in set" in Status at every screen size, and in the header on wide screens, instead of a red badge.
- Call the first page **Home** in the page title and the side rail, to match the phone tab, and use the same order in the side rail as the tabs. Call the core process **Monitoring engine** and the UI process **Web app**.
- Show the Save and Discard bar only when settings have unsaved changes. After a save it says the settings were saved and applied, then slides away.
- Show **Unsaved changes**, then "General settings saved and applied", and keep "Last saved" under the title. **Discard** now offers **Undo**, and a failed save stays on the page until it is fixed.
- Confirm **Restart** in a sheet instead of a browser popup. Messages appear above the tab bar on phones, and you can swipe them down.
- Make **Retry** stand out after a failed restart, and give the restart recovery buttons a full-size touch target.
- Fade Settings sections in when opened and keep the page where it was.
- Tell one story in Update Center: one headline, one next action, and a failure together with its reason and **Retry**. Install progress and check errors now sit beside the buttons that started them, and **Roll back** asks first.
- Use one name for each thing across the app: **Delivery** for the notification log tab, **Destination** for its filter, **Password sign-in** and **No sign-in**, **update window**, **Live TV** and **Recordings**.
- Rename **Notify me only** to **Install manually**, because that setting has never sent a notification.
- Say plainly what becomes public when you send a report, and that anyone with a backup file can read saved credentials. Pushover, Discord and other provider credentials are stored unencrypted. Only DVR API keys and webhooks are encrypted.
- Name the status and program in default recording notification titles, such as "Failed: The Bear". Custom templates are unchanged.
- Name the DVR in default disk alerts and shorten their titles to "Disk space low" and "Disk space critically low". Custom templates are unchanged.
- Show 25 rows per page in Notification Log, with a shorter row on phones.
- Explain failed notifications in a plain sentence with the original error one tap away, and say what to do next when History or the log cannot load.
- Say why a DVR is disconnected in Status: it timed out, the connection was refused or the host is unreachable, or the DVR answered with an HTTP error.
- Archive a saved DVR for 30 days when you remove it, with **Undo** right there. Saving applies the removal.
- Ask you to confirm before a backup file replaces your settings. A safety copy of the current files goes to /config/backups/ first.

### Fixed

- Record a low or critical disk warning in Recent Activity once per level instead of every few minutes while free space stays low. A new entry appears only when the level changes, disk space recovers, or your existing disk alert cooldown allows a re-alert. Repeated entries already in history are shown once.
- Fill in duration, episode title, summary and season and episode numbers for VOD playback in Watch History. The DVR sends these fields in lowercase and ChannelWatch only read the capitalized names. Progress now shows as a percentage and duration reads like "32m 19s".
- Keep two different recordings of the same program and channel as two entries in Recent Activity instead of one.
- Restore the default when you clear a disk threshold instead of saving 0. On a DVR's own tab, clearing a number returns that DVR to the global value. Critical must stay lower than warning, including what a DVR inherits from the global settings, and the error names the DVR.
- Keep the level of new disk alerts in Recent Activity, so a critical alert stays red. Alerts saved before this update show as warnings.
- Show a dash and a reason when a number could not be read, instead of 0 or a red label. After a failed refresh, the last good value stays with the time it was read.
- Show the reason and the next step when a sign-in, DVR test or restart fails, instead of a status code or a general failure message. A wrong password still says "Invalid username or password." Error messages stay until you close them.
- Keep unsaved settings when you move to another tab or the app restarts, and warn before you reload the page.
- Stop **Discard** from clearing a saved notification credential the next time you save.
- Refresh Settings after a restore, so the next save cannot overwrite what you restored.
- Ask you to sign in again above the page when your session ends, so what you were editing is still there afterwards.
- Stop asking a signed-in person to sign in when ChannelWatch is restarting or busy. The page says it cannot reach the server and keeps trying.
- Keep an unsent report or request when you go back and return.
- Save the update window when you press Enter in its fields, instead of reporting a save that changed nothing.
- Give each DVR you add its own ID, and stop a save that lists the same address twice or leaves a host blank.
- Keep routing you set on a new DVR before its first save.
- Stop saving a notification provider that is switched on with no details, instead of switching it off without a word.
- Hide archived DVRs from the header selector.
- Say "ChannelWatch is busy" when it is rate limiting, and stop blaming the container for errors that are not about it.
- Close an open sheet or menu when you go back to another tab, so it never sits on top of the wrong page.
- Move the side rail and the page together when the rail opens or closes, and hold a dragged sheet to your finger from the first movement.
- Stop messages from jumping when the save bar leaves, and stop Home replaying its entry fades when you come back to it.
- Keep the phone loading placeholder the same size as Home, so the page does not jump when it loads.
- Load the logo and About page images faster, and add proper icons for installing ChannelWatch on a phone home screen.
- Show messages above the save bar on wider screens, so an error no longer covers **Save** and **Discard**.
- Keep the **Report a problem** buttons visible at the bottom of the form on phones.
- Keep the mobile tab bar, DVR selector and page titles readable with large system text. Labels no longer break mid-word, and cards use less side padding.
- Keep words whole with large system text in activity and recording details, Diagnostics tests and DVR uptime rows. A word only breaks when it is wider than the screen.
- Keep compact controls finger-sized on tablets and on phones held sideways.
- Keep keyboard focus visible above the header, mobile tab bar and settings save bar on short screens.
- Stop sheets and section fades from moving on their own when your device is set to reduce motion, while a sheet still follows your finger, and skip the smooth scroll to the first problem in **Report a problem**.
- Stop the open sidebar from covering the DVR selector, remember whether it is open after a reload, and keep it as a rail on screens narrower than 1024 pixels.
- Make **See disk** answer on wide screens, where it now outlines the disk card and moves focus to it.
- Open the preset list from **Review presets** on the Alerts banner, instead of moving focus with nothing to see.
- Hide **Retry** in Update Center when there is nothing to retry, and stop saving the update mode again when you pick the one already in use.
- Close a filter sheet when the screen gets wider, so turning a phone no longer leaves a dim page that ignores taps.
- Hold the Update Center layout while its status loads, so **Update policy** does not jump down under the pointer.
- Show a hand and a hover state on buttons, tabs, dropdowns and clickable tiles, and add a tooltip and the current choice to the theme control.
- Start every page title at the same left edge, and give About a visible title with its name below the banner in both themes.
- Line up Settings controls: **Apply preset** with its dropdown, the Update Center notice icon with its text, field insets and widths, and the clock in the update window field.
- Use the same dropdowns in Maintenance Windows as everywhere else, give one DVR the full row, and bring an opened section into view instead of opening it below the fold.
- Make the Timezone label open its control, and say sign-in stays off until you finish setting it up, instead of repeating the no sign-in warning under the password choice.
- Stop printing raw text keys in the Diagnostics export.

## [1.6.4] - 2026-10-28

### Fixed

- Keep Watch History focused on playback and recording activity. DVR health and disk events remain in Recent Activity, while search, pagination, client filters and CSV exports use the same history scope. Existing activity is preserved, and no new setting is required ([#30](https://github.com/CoderLuii/ChannelWatch/issues/30)).

## [1.6.3] - 2026-10-27

### Fixed

- Keep diagnostic samples out of Recent Activity, Watch History, timelines and saved monitoring state. Mark sample notifications and logs with `[TEST]`, including custom templates, and keep sample channel details and artwork consistent ([#28](https://github.com/CoderLuii/ChannelWatch/issues/28)).
- Show disabled notification diagnostics as **Skipped**, with a reason and a separate count. Apply the tested DVR's alert settings before creating samples or attempting delivery, while keeping genuine connection and delivery errors visible as failures ([#29](https://github.com/CoderLuii/ChannelWatch/issues/29)).
- Show which DVR was tested. Diagnostic checks use the first enabled DVR.

### Security

- Update the pnpm package manager and release validation tools to supported security releases without changing notification providers or the minimum image foundation.

## [1.6.2] - 2026-10-26

### Fixed

- Show complete channel logos and program artwork in Recent Activity, Watch History and activity details instead of cropping them into narrow poster slots. Keep row text aligned when artwork is missing ([#28](https://github.com/CoderLuii/ChannelWatch/issues/28)).
- Run the selected diagnostic using its API command rather than its display label, so individual tests and **Run All Tests** reach the correct checks. Label the DVR API check accurately ([#29](https://github.com/CoderLuii/ChannelWatch/issues/29)).

## [1.6.1] - 2026-10-26

### Important

- Install v1.6.1 directly from **Settings > Updates** on v1.6.0, v1.5.3, v1.4.5, v1.4.1 or v1.4.0. No intermediate release or container recreation is needed.
- Automatic installation remains disabled. Install this release manually from Update Center.
- The v1.4.x app-only route keeps the image's existing Python packages, so those users can install the application in-app but need to replace the container with the v1.6.1 image to receive certifi 2026.10.19. The v1.5.3 and v1.6.0 protocol-4 route installs the signed application and official Python package generation together.

### Added

- Accept v1.6.0 as a direct signed Update Center source on both the current launcher and supported v1.4.x launchers.

### Changed

- Move Maintenance Windows below Recent Activity and Upcoming Recordings and keep it collapsed until opened, reducing dashboard scrolling without shrinking text ([#27](https://github.com/CoderLuii/ChannelWatch/issues/27)).
- Update Next.js to 16.4.2, React to 19.3.1, Zod to 4.6.7, axe-core Playwright to 4.14.0 and Playwright to 1.64.1 without changing the supported notification-provider set or v1.5.3 minimum image foundation.

### Fixed

- Let administrators explicitly disable Email and the other global notification providers while preserving untouched masked secrets, per-DVR overrides and encrypted settings ([#26](https://github.com/CoderLuii/ChannelWatch/issues/26)).
- Keep activity titles, artwork rows and compact dashboard cards aligned across narrow mobile, tablet and desktop widths.
- Give timeline, diagnostics and filter controls visible accessible names so their purpose remains clear to screen readers and automated accessibility checks.
- Require the release gate to qualify direct legacy updates and the exact signed v1.6.0-to-v1.6.1 chain on native AMD64 and ARM64 before publication.
- Bound Docker qualification and cleanup commands so an unresponsive daemon fails the check instead of hanging it.
- Handle pip's generated launchers on long build paths while keeping console scripts out of runtime packages.

### Security

- Refresh the official Python image to 3.14.9 with pip 26.2.2 and update the pinned Node build image. Keep the signed package generation compatible with Python 3.14.8 so retained containers can still update in-app.
- Update the signed Python runtime generation to certifi 2026.10.19 after the compromise of eight eMudhra intermediate CA keys. This version restores unaffected emSign roots and no longer trusts the affected emSign ECC Root CA G3 ([GHSA-6q48-6c7w-9gw2](https://github.com/advisories/GHSA-6q48-6c7w-9gw2)).
- Update the Vitest test toolchain to 4.1.12, which includes the upstream fixes for two @vitest/mocker advisories.

## [1.6.0] - 2026-10-16

### Important

- Install v1.6.0 directly from **Settings > Updates** on v1.5.3, v1.4.5, v1.4.1 or v1.4.0. No intermediate release or container recreation is needed.
- On v1.4.x images, the signed app-only update retains the existing Python packages. On v1.5.3 images, the signed runtime generation updates the application and packages together.
- Automatic installation is disabled for this first package release. Install it manually from Update Center.
- Python itself, operating-system libraries, Supervisor and image-owned startup and verification tools still use the container image update path.

### Added

- Install signed application and Python package updates together from **Settings > Updates** on compatible v1.5.3 images.
- Report the responding selected worker's package versions, loaded state and paths in update diagnostics without importing unloaded optional modules.

### Changed

- Refresh the interface for desktop, tablet and mobile, with clearer text, compact navigation and show artwork where available.
- Keep dashboard details compact until opened. Expanded Disk Space and Uptime cards align without stretching a collapsed neighbor.
- Improve settings navigation, dropdowns, dialogs, loading states and artwork fallbacks on smaller screens.
- Update charset-normalizer to 3.5.2, httptools to 0.9.0, Markdown to 3.11, opentelemetry-api to 1.45.1, pycparser to 3.11, python-dotenv to 1.2.4, SQLAlchemy to 2.1.4 and websockets to 17.2.
- Sign and validate the complete 40-package official Python closure with the application, including the eight updated packages.

### Fixed

- Refresh the dashboard after a successful rollback to the previous runtime.
- Keep the install result intact when checking for updates again immediately after installation.
- Handle overlapping restart requests on v1.4.x images without aborting the active restart.
- Show the recorded installation error instead of a generic server error when an update cannot be prepared.

### Known issues

- The older-client restart report in [issue #22](https://github.com/CoderLuii/ChannelWatch/issues/22) remains open. This release does not establish its cause or claim to resolve it.

## [1.5.3] - 2026-10-11

### Important

- Container image update required. Pull v1.5.3 and recreate the container with the same `/config` volume and existing external storage key configuration. Every published v1.4.x image needs this one-time update to receive launcher protocol 4.
- v1.5.3 supplies the image foundation. It does not publish a runtime-generation payload. Future compatible releases can deliver a complete signed application and official Python package generation through **Settings > Updates** in the same container.

### Added

- Let future compatible releases update the application and official Python packages together from **Settings > Updates**. ChannelWatch prepares, verifies, activates, and rolls back the complete signed runtime generation as one unit.

### Changed

- Keep Python interpreter, OS, glibc, Supervisor, and image-owned verifier updates on the container image path.
- Require future image-floor retention to pass compatibility, restart, and rollback checks on both native AMD64 and native ARM64.

### Fixed

- Keep `channelwatch doctor` on the image-owned application and Python environment, isolate it from selected-generation import paths, and report the actual diagnostic runtime identity.
- Keep runtime security tests independent of the hosted test interpreter's writable permissions while continuing to reject unsafe interpreter paths.
- Verify unpublished milestone recovery before publishing the replacement image and its four native migration reports.
- Make interrupted update preparation retryable after the current runtime starts again, while preserving the selected release and saved configuration.
- Keep update policy button labels readable on smaller screens.

### Known issues

- The older-client restart report in issue #22 remains open. Its cause has not been proven, and v1.5.3 does not claim to resolve it.

## [1.5.2] - 2026-10-11

### Important

- Publishing failed during native migration qualification because the release verifier environment lacked `httpx`. No v1.5.2 GitHub release, release assets, or container image was published. Use v1.5.3 instead. The original tag remains unchanged.

## [1.5.1] - 2026-10-11

### Important

- Publishing failed during candidate signing because the configured publication time preceded the candidate commit. No v1.5.1 GitHub release, release assets, or container image was published. Use v1.5.3 instead. The original tag remains unchanged.

## [1.5.0] - 2026-10-11

### Important

- Publishing failed in the source tests before any v1.5.0 release assets, container image, or GitHub release was published. Use v1.5.3 instead. The original tag remains unchanged.

## [1.4.5] - 2026-10-11

### Important

- Signed in-app update for the v1.4.0 image. You can install it from **Settings > Updates** without recreating the container.

### Fixed

- Keep the exact Apply or Retry job through temporary restart disconnects, resume it after Settings reopens, and refresh only when that job and the new runtime are ready.
- Show a compatible signed future image-required release as an announcement without treating its runtime bundle as an installable app update.
- Write the candidate transport context as exact canonical JSON bytes so the isolated signer can seal and hand off the verified release candidate.
- Verify that the failed v1.4.4, v1.4.3, and v1.4.2 tags have no GitHub releases before retaining v1.4.1 as the signed catalog predecessor.
- Check the exact versioned OpenVEX security document before publishing update assets.

## [1.4.4] - 2026-10-11

### Important

- Publishing failed during OpenVEX validation before any v1.4.4 app bundle, catalog, container image, or GitHub release was published. Use v1.4.5 instead.

### Fixed

- Keep the exact Apply or Retry job through temporary restart disconnects, resume it after Settings reopens, and refresh only when that job and the new runtime are ready.
- Show a compatible signed future image-required release as an announcement without treating its runtime bundle as an installable app update.
- Write the candidate transport context as exact canonical JSON bytes so the isolated signer can seal and hand off the verified release candidate.
- Verify that the failed v1.4.3 and v1.4.2 tags have no GitHub releases before retaining v1.4.1 as the signed catalog predecessor.

## [1.4.3] - 2026-10-11

### Important

- Publishing failed before any v1.4.3 app bundle, catalog, container image, or GitHub release was published. Use v1.4.5 instead.

### Fixed

- Keep the exact Apply or Retry job through temporary restart disconnects, resume it after Settings reopens, and refresh only when that job and the new runtime are ready.
- Show a compatible signed future image-required release as an announcement without treating its runtime bundle as an installable app update.
- Fetch complete release history in the signing job and verify that the failed v1.4.2 tag has no GitHub release before retaining v1.4.1 as the signed catalog predecessor.

## [1.4.2] - 2026-10-10

### Important

- Publishing failed before any v1.4.2 app bundle, catalog, container image, or GitHub release was published. Use v1.4.5 instead.

### Fixed

- Keep Update Center waiting through temporary restart disconnects, resume an active update after reopening Settings, and refresh once the matching job and new runtime are ready. Show recorded failures and prevent duplicate Apply or Retry requests while waiting.

## [1.4.1] - 2026-10-10

### Important

- Signed in-app update for the v1.4.0 image. You can install it from **Settings > Updates** without recreating the container.

### Fixed

- Correct the documented official Python image digest in the third-party license inventory so it matches the Dockerfile and corresponding-source map. Runtime dependencies and container behavior are unchanged.

## [1.4.0] - 2026-10-10

### Important

- Container image update required. Pull v1.4.0 and recreate the container with the same `/config` volume and existing external storage key configuration.

### Added

- Show potential maintenance windows for each DVR, with minimum duration, day, and time filters. Recording gaps use the configured timezone and exclude active and scheduled recordings. Unreachable, incomplete, and unobserved schedule periods stay marked as unknown.

### Fixed

- Show an available compatible app update separately from a newer container image recommendation. Signed-update checks, downgrade protection, and rollback behavior stay in place. Previously installed clients need an image update to receive the new selection behavior.

### Changed

- Refresh compatible Python and UI dependencies, the pinned official Python image, and release tools. Keep Apprise on its supported 1.x notification interface.

## [1.3.0] - 2026-10-06

### Important

- Container image update required. Pull v1.3.0 and recreate the container with the same `/config` volume and existing external storage key configuration.

### Changed

- Use the official Python 3.14.8 Debian Bookworm image in both Python stages. This restores the x86-64-v1 CPU baseline for older AMD64 hosts.
- Refresh compatible timezone data, UI libraries, PostCSS, and release scanning tools. Keep Apprise on its supported 1.x notification interface.
- Update the container source map and license archive for the Debian base.
- Allow a configured repository runner to handle trusted maintainer tag releases. Pull requests keep using GitHub-hosted runners.

### Fixed

- Keep `channelwatch doctor` working with the container's Python environment.
- Update the frontend's compatible `source-map-js` dependency to address its indexed-source-map denial-of-service advisory.
- Retry temporary connection failures while fetching pinned release license texts.

## [1.2.1] - 2026-10-05

### Important

- Signed in-app update for the v1.2.0 image. You can install it from **Settings > Updates** without recreating the container.

### Fixed

- Keep active scheduled recordings in tracking even when they were scheduled more than a day ago. Their start notifications stay Scheduled instead of being mislabeled Manual. Addresses #23.

### Changed

- Record a safe failure category when an update restart cannot start, while preserving the previous runtime. The original restart failure in #22 remains under investigation.

## [1.2.0] - 2026-10-01

### Important

- This release updates the container runtime and requires the v1.2.0 image. Preserve the existing `/config` volume and any external storage key when recreating the container; the Update Center cannot install this image update in-app.

### Changed

- Update Next.js to 16.3.8 for the September security fixes, and refresh compatible application, container, and build dependencies. The recording-alert fixes and Program image setting from v1.1.3 remain available.

### Fixed

- Check the restarted application's version and readiness after retrying an update, instead of showing a network error when the restart disconnects the dashboard. The initial restart failure reported in #22 is still under investigation.

## [1.1.3] - 2026-09-24

### Important

- Signed in-app update for the v1.1.0 image line. Operational v1.1.0–v1.1.2 installations do not need a newer container image.

### Fixed

- Check completed DVR recordings before declaring that a recording never started when its start event was missed. This prevents a recording that started and finished normally from producing a false missed-start alert while retaining alerts for genuinely missed recordings. Addresses #20.

### Added

- Add a **Program image** switch for Recording Outcomes alerts, including a per-DVR override. Turning it off removes artwork from delivered recording notifications while leaving dashboard artwork unchanged. Addresses #19.

### Changed

- Update the Next.js and Sharp versions used to build the web interface to patched releases.

## [1.1.2] - 2026-09-08

### Important

- Signed in-app update for the v1.1.0 image line. An operational v1.1.0 or v1.1.1 installation does not need a newer image.

### Fixed

- Prevent completed recordings from later being reported as interrupted when the public recording response omits the job ID. Resolve the exact file-to-job identity from DVR metadata for completion and periodic reconciliation, without matching by title or time. Addresses #15 and duplicate #17.
- Keep failed, malformed or unmatched identity lookups unknown instead of treating them as proof that an active recording disappeared. Use one additional file-list read for a reconciliation snapshot and retain explicit failure/cancellation handling.

## [1.1.1] - 2026-09-08

### Important

- Signed in-app update for the v1.1.0 image line. Existing operational v1.1.0 installations do not require a newer image; older image lines first need the v1.1.0 milestone.

### Fixed

- Preserve restart-dialog focus guards after a timeout so Safari keyboard focus stays within the recovery controls. This completes the timeout path of the v1.0.9 restart accessibility fix.
- Correct update-guide heading order, current version examples, and the distinction between application and container image versions. Restore every release comparison link and the current Unreleased comparison.
- Align documentation and security-question forms with canonical labels, reserve critical priority for maintainer triage, and make missing parser dependencies, empty label input and failed label updates return an error.

### Changed

- Remove six unused UI modules with no tracked import consumers. This maintenance cleanup does not change application behavior.

## [1.1.0] - 2026-09-08

### Important

- Container-image milestone: v1.1.0 requires the matching image. Preserve the existing configuration volume and storage key when recreating the container. Later 1.1.1 through 1.1.9 releases use the signed in-app path on this image line.

### Fixed

- Expire inactive API rate-limiter clients and cap retained identities without evicting active rate limits.
- Provide keyboard-accessible timeline counts by local time interval, including repeated daylight-saving hours and selected chart series.
- Contain mobile navigation focus, make its background inert, and restore focus after close or route changes.
- Require the existing documentation/configuration, Helm and source-security gates for tag publication.
- Retain authentic signed catalog entries for every published 1.0 release and reject a catalog missing its immediate predecessor.
- Generate legal asset and rebuild version identity from release metadata across app bundles and container images, preserving historical license/source evidence.
- Retain browser reports and first-attempt traces on both success and failure with seven-day retention.
- Wait for finite uptime-dialog transitions before checking accessibility in both themes and motion preferences.
- Explain public diagnostic-data privacy risks and direct reviewed attachments through the existing private support path.
- Align the security support table with the active 1.1 release line.

### Security

- Update the transitive Browserslist build dependency to 4.28.7, which fixes [two](https://github.com/browserslist/browserslist/security/advisories/GHSA-73wf-gq98-2v4g) [upstream advisories](https://github.com/browserslist/browserslist/security/advisories/GHSA-c83g-rgw3-j3cx) reported by the restored source-security gate.

## [1.0.9] - 2026-09-08

### Fixed

- Release activity cooldowns when durable storage rejects an event, allowing immediate retry without duplicating accepted events.
- Preserve unreadable recovery-journal bytes and database rows when targeted DVR deletion cannot safely filter the journal.
- Keep health transitions and recording outcomes pending until activity storage and eligible notification queues accept them; replay pending work after restart with stable event IDs.
- Make permanent DVR deletion recoverable across settings and storage failures, and report purge failures instead of silently claiming success.
- Keep the visible Settings tab synchronized with hash navigation and browser history while preserving unsaved values.
- Make all six General and Advanced Settings disclosures operable by keyboard and expose their expanded state.
- Name notification provider, webhook, credential and reset controls for assistive technology.
- Correct notification text contrast in light and dark provider, template and destination states.
- Give the restart overlay dialog semantics, contained focus and an inert background; restore focus after its page reload.
- Show dashboard stale-data warnings when system, recording or activity requests fail, and clear each warning after that data recovers.

### Update method

- Signed in-app update for the existing v1.0.0 image line. A newer container image is not required.

## [1.0.8] - 2026-08-28

### Changed

- Preserve a session-scoped post-update handoff so a newly activated frontend opens Dashboard Overview even if the browser reconstructs the route that initiated the update.
- Follow the short `starting` and `reconnecting` monitoring states with bounded background status checks, without polling the full dashboard or hiding a genuine persistent outage.
- Treat the immutable `channelwatch-image.json` record as the authoritative container version and use mutable environment metadata only as a compatibility fallback for historical images.

### Fixed

- Remove the need to click Home after a compatible in-app update.
- Remove the need to refresh the dashboard after monitoring completes its first post-update pass.
- Prevent a stale `CHANNELWATCH_IMAGE_VERSION` value retained by a container manager from displaying the wrong image version or launcher protocol.

### Security

- Fail closed when an embedded image record exists but is malformed instead of trusting a conflicting mutable environment claim.
- Keep v1.0.8 a signed in-app update with `image_required=false`; operational v1.0.0 through v1.0.7 installations do not require a container recreation.

## [1.0.7] - 2026-08-28

### Changed

- After a verified in-app update, hard-refresh the activated frontend directly onto Dashboard Overview instead of reopening the Settings page that initiated the update.
- Present the first bounded monitoring pass after Core restarts as `Monitoring starting` until the monitor publishes freshness.
- Apply the same dashboard handoff to successful official recovery updates while leaving rejected, failed, and timed-out updates on their current recovery screen.

### Fixed

- Prevent a normal post-update monitor initialization window from being shown as the alarming `Monitoring stopped` state.
- Prevent a successful Update Center apply from preserving the `#settings:updates` route across the required browser refresh.
- Refresh successful no-restart update completions once so the browser cannot keep stale application state.

### Security

- Preserve signed bundle verification, two-check startup verification, activation quorum, rollback, authentication, CSRF, and persistent `/config` protections.
- Keep v1.0.7 a signed in-app update with `image_required=false`; operational v1.0.0 through v1.0.6 installations do not require a container recreation.

## [1.0.6] - 2026-08-28

### Changed

- Make every selected app bundle serve its own static frontend, even when the underlying v1.0.0 through v1.0.5 container launcher still exports an older image-owned static path.
- Verify the actual HTML and referenced browser assets served over HTTP during minimum-image and historical-image update canaries.
- Exercise in-app activation, UI restart, rollback, reapply, and full container restart against every compatible v1.0 image before publication.

### Fixed

- Prevent an in-app update from pairing the newly activated backend with an older frontend inherited from the container image.
- Prevent the resulting Settings `Load failed` screen, apparently empty DVR configuration, clipped Update tab, and unsafe Save action after a successful update.
- Keep the selected frontend generation aligned after Supervisor restarts either child process and after the container itself restarts.

### Security

- Preserve signed bundle verification, activation quorum, rollback, authentication, CSRF, and persistent `/config` protections.
- Keep v1.0.6 a signed in-app update with `image_required=false`; operational v1.0.0 through v1.0.5 installations do not require a container recreation.

## [1.0.5] - 2026-08-27

### Changed

- Wait for two consecutive healthy post-update checks before refreshing the browser, including successful startup and authenticated Settings reads.
- Show a focused retry screen while Settings are temporarily unavailable during a restart instead of rendering an empty configuration form.

### Fixed

- Prevent an in-app update from refreshing during a short-lived UI startup window and producing Safari's generic `Load failed` message.
- Prevent a temporary Settings request failure from making saved DVRs, timezone, and other values appear missing.
- Remove Save and Discard actions until the real settings have loaded, preventing an empty form from replacing preserved configuration.
- Let the Settings page recover in place after the restarted backend is stable without requiring a container restart.

### Security

- Preserve signed bundle verification, activation quorum, rollback, authentication, CSRF, and persistent `/config` protections.
- Keep v1.0.5 a signed in-app update with `image_required=false`; no container recreation is required for operational v1.0.0 through v1.0.4 installations.

## [1.0.4] - 2026-08-27

### Changed

- Make each 24-Hour Timeline hover describe one stable 20-minute interval with explicit Live TV, Recordings, and VOD event counts.
- Keep all three named activity rows visible in the tooltip, including honest zero counts, so the chart meaning is clear without an unnamed summary value.

### Fixed

- Remove the visible zero-valued hover dots that made the beginning of the timeline look like recorded activity when no event occurred there.
- Preserve events in the first visible interval without inserting a synthetic leading zero that shifts or obscures the first real count.
- Select the timeline interval from the actual activity payload rather than relying on Recharts payload order, keeping interval labels and counts aligned at chart boundaries.
- Require the static HTML shell to revalidate after refresh so an activated in-app update does not leave the browser bootstrapping an older cached frontend.

### Security

- Preserve existing authenticated activity-history access, public-health privacy, signed catalog and bundle verification, activation quorum, backup, and rollback protections.
- Keep v1.0.4 a signed in-app update with `image_required=false`; no container recreation is required for operational v1.0.0 through v1.0.3 installations.

## [1.0.3] - 2026-08-27

### Changed

- Define the 24-Hour Timeline as detected activity-event counts grouped into 20-minute intervals. The chart does not represent simultaneous streams, viewing duration, or stream-hours.
- Use discrete step geometry, real timestamp ticks, and exact interval labels so the graph, cursor position, tooltip time, and event counts describe the same interval.
- Load the complete 24-hour timeline through bounded pagination while keeping longer Recent Activity views capped at 250 records.

### Fixed

- Prevent smoothed chart interpolation from drawing activity peaks over intervals whose tooltip correctly contained zero events.
- Remove the unnamed zero-valued tooltip row that was created by the previous current-time marker.
- Keep selected-DVR timeline requests within the backend's supported 100-row page limit instead of returning HTTP 422, and deduplicate activity UUIDs across pages.
- Show the actual title and clean Channels client name for recorded and VOD playback in Active Streams instead of displaying `Unknown` or including playback progress in the client label.
- Make the legacy and v1 stream-detail endpoints use the same metadata parser without changing their response contracts.

### Security

- Preserve existing authentication, activity-history privacy, DVR destination validation, signed-update verification, and v1.0.0 runtime compatibility boundaries.
- Keep v1.0.3 a signed in-app update with `image_required=false`; no container recreation is required for operational v1.0.0 through v1.0.2 installations.

### Reliability

- Make the early-SIGHUP Linux release test consume the complete buffered startup stream, preventing a healthy Core process from being mistaken for a startup timeout under CI load.

## [1.0.2] - 2026-08-27

### Important

- Operational v1.0.0 and v1.0.1 installations update normally through **Settings > Updates**. An installation already trapped by a persistent `Another update operation is already running` error can preserve `/config` and recreate with the optional v1.0.2 image once; saved DVRs, credentials, settings, and history remain intact.

### Changed

- Serialize scheduler-state reads and writes with an operating-system-held advisory lock. A lock is busy only while another process genuinely owns it, rather than whenever a marker file exists.
- Keep v1.0.2 a signed in-app update for the v1.0.0 runtime with `image_required=false`, while publishing the normal multi-architecture image as a recovery and fresh-install option.

### Fixed

- Recover automatically from the abandoned `update-scheduler.lock` marker that could make Check, Apply, policy loading, and automatic updates return `ERR_UPDATE_LOCKED` indefinitely even when no update was running.
- Prevent Core/UI restarts, same-process ownership metadata, PID reuse, exceptions, and leftover lock files from permanently blocking later Update Center operations.
- Preserve fail-closed handling for symlinked, hard-linked, special, or otherwise unsafe scheduler lock paths while allowing verified legacy markers to be retired safely.

### Security

- Continue requiring signed compatible bundles, exact digest verification, pre-update backup, activation quorum, and rollback while changing only scheduler-state serialization.

## [1.0.1] - 2026-08-26

### Added

- Add Alert policy presets for Monitor Only, Important Only, Balanced, and Everything while keeping Save Settings as the only persistence action and preserving every existing installation's choices and per-DVR overrides.
- Add deterministic recording failed, skipped, missed, interrupted, cancelled, started, and completed outcomes, plus one DVR-unreachable alert and its corresponding recovery alert per confirmed outage.
- Add exact Channels client filtering to Recent Activity, Watch History, per-DVR history, and existing activity exports without changing the aggregate 24-Hour Timeline.
- Add Core and UI uptime definitions plus a compact, accessible DVR uptime dialog for every configured DVR.
- Add a permanent Help & Feedback page with the existing secure problem-report flow, a lightweight feature/change request form that omits diagnostics, and external help links.

### Changed

- Use Important Only for fresh installations. Upgrades preserve all existing notification choices and initialize new operational delivery switches off until the administrator deliberately changes them.
- Reorganize Alerts so DVR health and recording problems appear before routine viewing notifications, with semantic disclosure buttons, mobile-safe one-column controls, and clear global or per-DVR scope.
- Rename System Uptime to ChannelWatch Uptime and identify Core as the primary monitoring process while showing UI uptime separately.
- Keep feature-request text and optional screenshots only in page memory until success or explicit discard; no DVR inventory, logs, credentials, or debug bundle is attached.
- Keep v1.0.1 as a signed in-app update for the v1.0.0 image. No image pull or container recreation is required.

### Fixed

- Prevent stale v0.9.19 cache and completed jobs from appearing as an applicable update or an active operation on v1.0.0 and newer installations.
- Prevent duplicate manual and scheduled update checks from blanking trusted version information or creating misleading busy state.
- Deduplicate operational recording outcomes across event-stream and reconciled job state, defer missed/interrupted decisions while a DVR is unreachable, and preserve pending decisions across restart.
- Keep one DVR's outage, recording job identifiers, client facets, and alert delivery state isolated from every other DVR.

### Security

- Keep public health probes free of DVR uptime, client, recording, alert, and update-operation details; these remain authenticated interfaces.
- Keep feature-request diagnostics excluded by construction and preserve the existing proof, attachment, origin, CSRF, rate-limit, and private-contact boundaries.
- Continue requiring signed, compatible app bundles and the v1.0.0 runtime baseline while keeping `image_required=false` for v1.0.1.

## [1.0.0] - 2026-08-26

### Important

- Establish v1.0.0 as the first intentional container-image milestone. Preserve `/config`, pull or recreate with the `1.0.0` image once, and use the in-app Update Center for v1.0.1 through v1.0.9.

### Added

- Enforce the post-v1 release cadence in release tooling: every `X.Y.0` release requires the matching container image, `X.Y.1` through `X.Y.9` remain in-app releases, and patch numbers above 9 are rejected in favor of the next minor milestone.
- Show that an update check is already in progress while retaining the last trustworthy application, image, runtime, and release status.

### Fixed

- Prevent a concurrent scheduled and manual update check from replacing every Update Center version field with `Unknown`.
- Validate release delivery metadata against the version milestone before signing or publication, preventing an in-app patch release from accidentally requiring a newer container image.

### Changed

- Treat v1.0.0 as an explicit image refresh that establishes the base for the v1.0.x in-app update line.
- Keep the signed v2 catalog as the source for update availability while leaving the legacy v1 bridge pinned to v0.9.18.

## [0.9.19] - 2026-08-26

### Changed

- Make SQLite the authoritative activity store for core event writes, dashboard queries, per-DVR history, feeds, backups, retention, clear-history operations, and DVR hard deletion.
- Keep `activity_history.json` as a bounded recovery journal for historical migrations, temporary SQLite failures, and rollback compatibility, with idempotent reconciliation by activity UUID.
- Keep the legacy v1 update feed pinned to v0.9.18 while delivering v0.9.19 to v0.9.18 and newer installations through the signed v2 Update Center catalog.
- Preserve a complete 48-hour review interval before automatic installation is allowed.

### Fixed

- Restore valid live-TV, VOD, movie, episode, recording, disk, and test activity that was detected and preserved in JSON but hidden whenever an empty SQLite activity table existed.
- Make Recent Activity, the 24-Hour Timeline, per-DVR history, and activity feeds read the same merged durable view without duplicate events during migration or recovery.
- Include valid pending recovery-journal activity in SQLite backup snapshots instead of silently omitting it.
- Remove activity from both durable representations when history is cleared or a DVR is permanently deleted.
- Preserve malformed recovery journals in private quarantine files and report storage degradation without replacing valid SQLite history.
- Refresh the pinned Skopeo publication helper after the old digest disappeared upstream.
- Make the early-SIGHUP Linux test use unbuffered child output instead of pipe timing.
- Install constrained runtime dependencies before every pinned-v1 bridge verification step.
- Make the single release workflow finish every non-publishing gate before it creates a public tag or publishes artifacts.

### Security

- Keep unauthenticated health responses minimal while adding only non-sensitive activity-storage status and counts to authenticated health diagnostics.
- Continue managing credential encryption automatically under persistent `/config`; no DVR credential re-entry or user-managed storage key is required for this update.

## [0.9.18] - 2026-08-25

### Important

- The immutable published v0.9.9 and v0.9.10 entrypoints cannot activate v0.9.18 safely through their old in-app bridge. If you are still on either image, preserve `/config`, pull/recreate the v0.9.18 image once, let v0.9.18 repair any stale legacy update marker without discarding the preserved configuration, and then use the improved Update Center for future releases.

### Added

- Add application-managed local encryption-key creation under persistent `/config`, with no secret variable, key prompt, or manual key-generation step for fresh installations.
- Add authenticated, rate-limited legacy recovery that can use the old wrapping value for an envelope created by v0.9.5–v0.9.17, or an original raw 32-byte key once, plus a confirmed last-resort reset that preserves non-secret settings and history.
- Add a narrowly scoped official signed recovery-update path so an installation blocked before administrator login can still check and apply a compatible fix using short-lived same-origin CSRF and exact typed confirmation, without accepting custom sources or downgrades.
- Add an automatic signed-update policy, defaulting to a 03:00–05:00 local maintenance window, with notify-only, bounded postpone, retry, failure quarantine, and rollback controls.
- Show the application version, container image version, runtime source, launcher protocol, and whether an eventual image refresh is recommended or required.

### Changed

- Make Update Center the normal upgrade path from operational v0.9.11–v0.9.17 installations, prominently including v0.9.15, v0.9.16, and v0.9.17; compatible app updates are signed, backed up, activated atomically, validated after restart, and rollback-capable.
- Keep the schema-1 stable feed permanently pinned to the v0.9.18 bridge for v0.9.11–v0.9.17 clients, while v0.9.18 and later independently select compatible releases from the new signed schema-2 catalog.
- Classify v0.9.9 and v0.9.10 honestly as immutable image-pull-only exceptions; their in-bundle safeguards remain defense-in-depth and are not counted as proof that those published images can activate the bundle.
- Remove the required `CHANNELWATCH_SECRET_STORAGE_KEY` from Compose, Helm, Unraid, and fresh-install documentation. Existing values remain accepted only as deprecated one-time legacy migration input.
- Require v0.9.9, v0.9.10, and an already-blocked v0.9.17 missing-key installation to pull/recreate the v0.9.18 image once while preserving `/config`; operational v0.9.11–v0.9.17 installations can install v0.9.18 directly in Update Center.
- Keep login reachable when older protected credentials need attention, pause only work that needs the locked credentials, and present generic authenticated recovery guidance without exposing key details.
- Keep dirty support-report drafts and private attachments in page memory while showing a restart countdown and one server-authorized 24-hour postponement before a scheduled automatic update.

### Fixed

- Require the core process to confirm that notification queues remain held before an automatic update can begin, renew that hold throughout apply, and fail closed when the two-process handshake cannot be confirmed.
- Stop fresh third-party one-click and ordinary Docker installations from appearing partly healthy while monitoring is blocked by a missing deployment key.
- Let a mature, already-secured `/config` continue read-only monitoring when its storage is later remounted read-only, while disabling persistent logs, state changes, updates, and other writes until storage is repaired.
- Keep existing RBAC sessions and API-key access usable in read-only mode; creating or revoking sessions, changing credentials, and every other persistent mutation returns an actionable error until `/config` is writable. Monitoring and delivery continue, but secondary session, stream-count, activity, and delivery-history diagnostics may remain stale while writes are unavailable.
- Prevent Helm upgrades from deadlocking against the single-writer `/config` lock by using a `Recreate` Deployment, and restart the pod when the chart-managed ConfigMap or Secret changes.
- Preserve the logical encryption key and saved credentials when a recoverable v0.9.5–v0.9.17 legacy envelope is converted to the application-managed local format.
- Preserve legacy envelopes and settings byte-for-byte when their old input is missing or wrong, and offer authenticated recovery or an explicit protected-credential-only reset instead of overwriting them.
- Distinguish an in-app application upgrade from the container image underneath it, so a compatible v0.9.18 release is not unnecessarily blocked on an image pull.

### Security

- Continue encrypting DVR API keys and custom webhook URLs/secrets at rest while eliminating the fragile user-managed wrapping-key dependency from normal operation.
- Keep official signature, digest, ABI, schema, source allowlist, release revocation, backup, activation quorum, health, quarantine, and rollback checks mandatory for every automatic or manually retried update.
- Never place recovery values or raw key files in browser storage, settings, logs, API responses, evidence, release artifacts, or container metadata.
- Treat full `/config` access and complete backups as credential-bearing because they contain both encrypted settings and the application-managed local decryption key.
- Keep `settings.json`, managed keys, private backups, recovery snapshots, and maintenance transaction files owner-only, and fail closed on linked, special, oversized, or unstable key/settings paths.

## [0.9.17] - 2026-08-23

### Added

- Add a privacy-preserving runtime preflight endpoint and setup-required screen for deployments that omit, shorten, or mismatch the external secret-storage key.
- Add a DVR-specific destination policy that safely supports private-LAN, single-label, `.local`, public, IPv6 unique-local, and Tailscale MagicDNS hosts while pinning the validated DNS address to each outbound connection.
- Document that fresh installs from the third-party Project One-Click template remain setup-required until the operator runs `openssl rand -base64 48`, adds the result as `CHANNELWATCH_SECRET_STORAGE_KEY`, pulls and recreates the v0.9.17 container without deleting `/config`, and preserves that same key across upgrades, restores, and host migrations; the external project is not modified or contacted.

### Changed

- Keep the core process stable and responsive to shutdown while protected runtime setup is blocked, without starting monitors, notifications, migrations, or update readiness.
- Await notification diagnostics end to end with a bounded delivery deadline so a passing result means at least one configured destination accepted the test alert.
- Solve signed support-report proof challenges in a cancellable browser worker with a 30-second deadline and non-sensitive progress reporting.
- Determine restart recovery from UI liveness and startup probes, then report degraded monitoring separately from a failed restart.
- Mark v0.9.17 as container image required because secret-storage recovery must work before the core monitor can use an app-only update path.

### Fixed

- Replace fresh-install Supervisor crash loops with an actionable setup-required state while preserving fail-closed external key separation.
- Preserve existing plaintext encryption keys for compatibility, warn that migration is recommended, and atomically envelope the same logical key after a valid deployment key is supplied.
- Stop channel, VOD, and recording notification tests from reporting success for a coroutine that was not awaited or a queued-but-undelivered alert.
- Keep report text, screenshots, and debug bundles in memory after proof timeout or network failure until successful submission, explicit removal or discard, or page navigation.
- Stop a healthy restarted UI from being mislabeled as failed solely because a DVR remains offline or runtime setup still needs attention.
- Reject DNS results that include any loopback, link-local, metadata, multicast, unspecified, reserved, or otherwise forbidden destination even when another answer is safe.

### Security

- Continue requiring a stable operator-managed secret-storage key of at least 32 trimmed characters; ChannelWatch does not generate, display, upload, persist, or recover that deployment secret.
- Keep the general outbound URL validator unchanged while applying the new hostname support only to Channels DVR connections.
- Keep unauthenticated health probes minimal and expose only fixed, non-secret blocker codes through the new bootstrap preflight endpoint.
- Require users to pull and recreate the v0.9.17 image while preserving `/config`; removing or changing an established wrapping key remains fail closed.

## [0.9.16] - 2026-08-22

### Added

- Add an always-running monitor reconciler that adopts new DVR configuration without a process restart and retries unavailable DVRs with interruptible exponential backoff.
- Add an explicit `CW_TRUSTED_PROXIES` allowlist for validated forwarded client and scheme handling.
- Add Helm support for a required chart-managed secret-storage key or an operator-managed existing Secret.
- Add browser/backend API contract checks and non-publishing push/pull-request CI jobs for Python, frontend, browser, docs/config, Helm, container, and security gates.
- Add a visible session logout control that uses the established CSRF-protected API contract.
- Add a release-specific OpenVEX record with machine-checked runtime vulnerability dispositions.

### Changed

- Reconcile changed DVR monitors concurrently within one bounded freshness window and expose setup/degraded state through minimal unauthenticated probes.
- Make notification rate limiting installation-wide and isolate circuit breakers by DVR, channel, provider, and destination.
- Coordinate Update Center activation with generation-specific core and UI readiness markers, a bounded deadline, and whole-container recovery.
- Mark v0.9.16 as container image required because launcher, entrypoint, lifecycle, and Helm behavior changed.
- Bound Channels DVR XMLTV downloads and parsing, preserve a healthy guide cache after malformed input, and extend the tested DVR range through build `2026.08.07.0346`.
- Refresh the pinned multi-architecture Chainguard Python inputs and pin the build-stage timezone package to the reviewed Wolfi version.

### Fixed

- Recover automatically when zero DVRs are configured or one or all configured DVRs are unreachable at startup.
- Stop and unregister failed replacement monitor tasks without multiplying hot-reload waits across DVRs.
- Restore the previous runtime selection when update restart or activation fails, reject stale/reused locks, and validate trusted redirects before reading response bodies.
- Require CSRF for logout, keep detailed DVR health authenticated, and prevent untrusted forwarding headers from changing cookies or rate-limit identity.
- Reject malformed explicit notification routing instead of broadening delivery and keep slow provider retries off the event loop.
- Require the Helm runtime secret-storage key and preserve production static export while adding a development-only same-origin API proxy.
- Keep unauthenticated readiness responses minimal while documenting authenticated per-DVR health diagnostics accurately.
- Start reliably on Docker Desktop virtiofs bind mounts by verifying config writes after privilege drop when ownership metadata is virtualized, while keeping native ownership mismatches fail closed.
- Keep the single-replica Helm Service reachable for first-run setup and diagnostics while preserving degraded monitoring readiness on the Pod.

### Security

- Fail closed on supplemental-group or effective-identity privilege-drop failures.
- Harden release publication against stale/divergent tags, mutable published releases, and concurrent publication races.
- Keep live DVR verification read-only and notification verification on disposable local sinks.
- Reject non-ASCII update hosts before trusted-host validation and publish reviewed Python runtime dispositions with release assets.
- Build and scan exact amd64 and arm64 release-candidate images before registry authentication or publication begins.
- Pin the release runtimes, copy one already-scanned multi-architecture OCI layout to only the exact version and `latest` tags with digest and platform-descriptor verification, and align the isolated Docker config and temporary home so provenance attestation reuses the authenticated registry session.
- Keep the required root-starting entrypoint exception narrow, documented, expiring, and enforced by the ordinary Trivy CI gate.
- Bundle ChannelWatch notices, complete applicable copyleft license texts, and an exact corresponding-source map with both the image and app-update archive; attach exact amd64/arm64 SPDX and CycloneDX SBOMs and checksum every non-checksum release asset before registry publication.

## [0.9.15] - 2026-08-14

### Changed

- Allow the release workflow to wait through normal site-deployment timing before it verifies the stable Update Center metadata.

### Fixed

- Make browsers running this version wait for a compatible update restart to finish, confirm the target bundle is active, and then reload the interface.
- Remove embedded credentials, private network addresses, secret-like values, unsafe links, and unintended mentions from the public problem-report preview.

### Security

- Strengthen the public/private boundary for problem reports before report text leaves ChannelWatch.

## [0.9.14] - 2026-08-13

### Fixed

- Make problem-report review work on local-network addresses where secure browser APIs are unavailable.
- Keep reporting status, retry, offline fallback, and validation messages accurate and actionable during network and provider failures.
- Improve update impact detection so version-only container metadata changes do not incorrectly require a new image.

### Security

- Strengthen support-package validation and preserve the public/private reporting boundary across retries and recovery.

## [0.9.13] - 2026-08-12

### Changed

- Enable live problem-report submission in the official container while preserving dry-run behavior for source and development environments.
- Make report preview, submission, delivery, retry, and fallback states explicit in the interface.
- Mark v0.9.13 as container image update required because the official image reporting configuration changes.

### Fixed

- Keep report drafts and attachments available after a submission failure.
- Display and download the support code so local browser clipboard restrictions cannot block manual reporting.
- Accept supported ChannelWatch LAN origins on custom mapped ports and prevent retries from creating duplicate public issues.

### Security

- Add durable submission coordination, layered request throttling, stricter attachment validation, and automated public/private data-boundary checks.

## [0.9.12] - 2026-08-11

### Changed

- Update the Python runtime, web UI libraries, build tools, container base images, and release actions to their latest stable compatible versions.
- Install Python dependencies from reviewed constraints and pin container base images by digest so release builds use the versions tested for this update.
- Mark v0.9.12 as container image update required because it changes Python and container dependencies.

### Security

- Refresh transitive frontend packages to patched releases and verify the shipped dependency trees have no known package advisories.

## [0.9.11] - 2026-07-29

### Changed

- Keep long-running Channels DVR event streams open during valid idle periods while retaining the connection timeout, health poll, retry backoff, and `Retry-After` handling.
- Read the stream-card image preference from the existing UI settings snapshot instead of rebuilding core settings during dashboard refreshes.
- Generate release notes and Update Center highlights from the v0.9.11 changelog, with explicit release metadata marking this as an image-required update.
- Run the Python test suite and `compileall` before the release workflow creates a draft release.

### Fixed

- Stop quiet DVR event streams from entering the 1, 2, 4, 8, 16, and 32-second reconnect sequence after five seconds without an event.
- Treat unexpected stream closure, failed health polls, and non-success responses as disconnected while keeping reconnect waits interruptible during shutdown.
- Stop routine dashboard stream requests from repeating the `TZ` override message.
- Return `ERR_UPDATE_JOB_NOT_FOUND` when an Update Center job ID does not match the persisted operation.
- Replace the generated supervisor config before each container start so Update Center restarts can safely return to the image runtime.
- Offer image-runtime rollback in the Update Center while an active app bundle is selected.

## [0.9.10] - 2026-06-25

### Changed

- Show v0.9.10 as container image update required because it repairs Docker entrypoint and runtime launcher behavior.
- Run the Docker entrypoint through `/venv/bin/python` so the stable image launcher can resolve Update Center runtime state with installed dependencies.
- Pass core launcher arguments such as `--stay-alive` through `runtime_launcher.py` while keeping unsupported UI launcher arguments rejected.
- Treat blank DVR names as optional by falling back to the DVR host or IP during settings load, settings save, health checks, `/api/v1/dvrs`, and core DVR connections.

### Fixed

- Preserve settings `_version` metadata when defaults are merged so schema migration backups do not repeat after settings reloads.
- Accept UTF-8-with-BOM `settings.json` files so Windows-edited configs do not block startup.
- Keep v0.9.10 release notes focused on the repair instead of repeating old known-limit sections.

## [0.9.9] - 2026-06-24

### Added

- Add the in-app Update Center under Settings so compatible app-only releases can be checked, verified, backed up, applied, restarted, and rolled back from the web UI.
- Publish signed app-bundle release assets and a signed update manifest for trusted Update Center checks.
- Add a stable image launcher that can activate a verified app bundle and roll back to the prior runtime if activation fails.

### Changed

- Keep future runtime-changing releases on the normal container image update path by marking them as image-required instead of forcing unsafe in-app updates.
- Extend the release workflow to build, sign, upload, and site-sync Update Center bundle metadata without adding extra workflow files.

### Security

- Verify update manifests and bundles with Ed25519 signatures, SHA256 hashes, trusted release hosts, strict bundle path checks, and a runtime ABI/schema compatibility gate.

## [0.9.8] - 2026-06-23

### Added

- Add trusted local notification destinations for private LAN webhook receivers and HTTP-style custom Apprise URLs.

### Changed

- Keep local, loopback, link-local, reserved, and metadata destinations blocked by default while allowing operators to approve an exact private LAN scheme, host, and port from Settings.

### Security

- Preserve SSRF protections for image fetching and all non-notification outbound URLs. Metadata, link-local, loopback, reserved, malformed, and unresolved destinations cannot be trusted.

## [0.9.7] - 2026-06-23

### Changed

- Keep live-watch and DVR playback notifications to a single outer Apprise delivery attempt so provider rate limits do not stall the event stream.

### Fixed

- Record Channel Watching activity and session cooldown before provider delivery so Recent Activity stays current even when a notification provider fails or rate-limits.

## [0.9.6] - 2026-06-23

### Changed

- Keep the in-app `Report a Problem` submit path free of hosted bot verification while preserving the protected public upload portal.
- Show the normal first monitor pass as `Monitoring starting` instead of presenting startup freshness as a degraded state.

### Fixed

- Allow local ChannelWatch installs to submit support-code reports to the hosted intake service without showing an in-app verification widget.
- Return a structured restart error when supervisor control is unavailable instead of leaving the restart overlay waiting indefinitely.

### Security

- Keep bot verification scoped to the public report upload portal, where anonymous traffic can reach it, while continuing to validate support codes for report intake.

## [0.9.5] - 2026-06-23

### Changed

- Keep legacy browser API keys in memory only instead of storing them in browser session storage.

### Fixed

- Escape report-intake diagnostics more defensively so pasted status text cannot break the public issue preview table.

### Security

- Store newly written local secret files with an encrypted envelope using `CHANNELWATCH_SECRET_STORAGE_KEY`, while preserving existing installs through migration-safe reads.

## [0.9.4] - 2026-06-23

### Changed

- Use a local supervisor Unix socket for internal process control instead of generated supervisor HTTP credentials.
- Keep Docker image publishing focused on `latest` and the exact release version tag only.

### Fixed

- Allow the configured report-intake endpoint in the UI content security policy so live report submission can reach the hosted intake service.
- Route live report submissions that require hosted verification into the secure upload path instead of showing a generic browser fetch failure.
- Keep startup and DVR target validation responses generic while logging rejected targets internally with redaction.

### Security

- Encrypt webhook URLs and shared secrets at rest using the existing ChannelWatch Fernet key.
- Stop printing generated `reset-admin-password` values; omitting `--password` now uses a hidden prompt.

## [0.9.3] - 2026-06-23

### Added

- Add a `Report a Problem` flow in Diagnostics with sanitized report previews, optional GetChannels/GitHub/email contact fields, screenshot uploads, and ChannelWatch debug-bundle ZIP validation.
- Add a manual upload path with support codes and offline report packages for installs that cannot submit directly from the container.
- Add the hosted report intake handoff to the ChannelWatch site for creating public issues while sending private screenshots, debug bundles, and private email details only to CoderLuii.

### Changed

- Point manual uploads to the hosted ChannelWatch report portal instead of requiring GitHub knowledge from reporters.
- Keep report-intake API failures on the structured error catalog so UI errors remain consistent with the rest of the app.

### Security

- Keep private emails, screenshot filenames, screenshots, debug bundles, raw logs, tokens, and private config values out of the public GitHub issue body.
- Require support-code validation for hosted report uploads and keep production verification on the hosted intake path.

## [0.9.2] - 2026-06-22

### Fixed

- Fix the dashboard Disk Space card so large free-space values display in TB instead of being shown with a hardcoded GB label.
- Use the same 1024-based disk size formatter for dashboard and diagnostics storage displays.

## [0.9.1] - 2026-06-21

### Fixed

- Align public documentation, operator guidance, release metadata, and deployment examples with the current v0.9 release line.
- Remove stale unused dependency entries from runtime and UI manifests.
- Make webhook receiver examples require an explicit shared secret instead of falling back to placeholder values.

## [0.9.0] - 2026-06-21

### Added

- Add multi-DVR support across configuration, monitoring orchestration, per-DVR status, per-DVR history, and per-DVR session isolation.
- Add stable v1 API routes under `/api/v1` for new integrations.
- Add compatibility feed aliases `/api/v1/calendar.ics`, `/api/v1/feed.rss`, and `/api/v1/feed.atom` alongside canonical `/api/v1/feeds/*` paths.
- Add health, readiness, and metrics endpoints for monitoring and container orchestration.
- Add cached per-DVR Channels DVR version metadata to `/healthz/ready` responses without adding fresh DVR calls to the readiness path.
- Add a first-run wizard with network discovery, manual DVR add, and connection testing for initial setup.
- Add backup and restore workflows in the admin UI and API.
- Add sanitized debug-bundle generation in the UI and doctor CLI.
- Add per-DVR notification routing, structured delivery logs, retry behavior, and circuit-breaker protection.
- Add a notification plugin loader with a documented provider ABC and example plugin.
- Add security status UI reporting for API-key-only, RBAC with fallback, RBAC-only, and auth-disabled states.
- Add community, legal, privacy, security, and release metadata docs for the v0.9 release.
- Add Helm chart assets for Kubernetes deployment with single-replica operation only, including optional `networking.k8s.io/v1` Ingress support.
- Add `artwork_fallback_exhausted` to recording responses so the UI can distinguish true artwork exhaustion from older payloads that simply lack the field.

### Changed

- Move settings to a versioned migration pipeline with automatic backup before migration.
- Migrate older single-DVR installs into `dvr_servers` with canonical DVR IDs derived from `host:port`.
- Update disk-space monitoring with warning and critical thresholds, startup grace, and quieter repeat behavior.
- Make notification delivery, routing, and security posture more visible to operators in the UI.
- Move blocking Apprise notification delivery behind async wrappers using `asyncio.to_thread` while keeping the synchronous provider APIs for compatibility.
- Document that `notification_routing` is the authoritative persisted field name for the routing matrix concept used in earlier plans.
- Update operational docs to describe the real v0.9 product surface instead of the earlier narrowed release track.

### Removed

- Defer the planned `CW_DVR_<N>_*` environment-variable pattern and `/config/dvrs.yaml` loader. Per-DVR setup through comma-separated `CHANNELS_DVR_SERVERS` `Name@host:port` entries remains supported.
- Defer full removal of the event monitor threading layer. The core has an asyncio entry point and per-DVR task groups, but v0.9 ships a tested mixed model.
- Defer full removal of legacy `CHANNELS_DVR_HOST` and `CHANNELS_DVR_PORT` settings until v1.1. They still work with loud startup warnings.

### Fixed

- Fix documentation gaps that previously left v0.9 features under-described or listed as future work.
- Fix backup and settings guidance so it explains schema backups, restore behavior, and legacy env-var warnings.
- Fix privacy and plugin docs so they describe shipped backup, debug-bundle, and plugin-loader behavior.

### Security

- Add an honest security posture document covering auth modes, CSRF protections, cookie handling, at-rest encryption limits, plugin trust boundaries, and private disclosure flow.
- Add a zero-telemetry privacy explanation with user-supplied DSN handling, debug-bundle masking rules, and GDPR / UK GDPR controller-responsibility notes for multi-user deployments.
- Keep crash reporting off by default. A user-supplied Sentry or GlitchTip DSN can be saved and masked, but no crash-reporting client is wired in v0.9.
- Make the release workflow fail when a semver tag has no matching `docs/releases/CHANGELOG.md` entry, preventing undocumented Docker image releases.

### Known Limits

- Per-DVR setup through comma-separated `CHANNELS_DVR_SERVERS` `Name@host:port` entries is supported in v0.9, but the planned `CW_DVR_<N>_*` environment-variable pattern and `/config/dvrs.yaml` loader are deferred. Existing `CHANNELS_DVR_SERVERS` and legacy compatibility paths remain the supported setup choices for this release.
- Authentication ships with API-key support and optional RBAC cookie sessions, but optional HTTP Basic Auth is not included yet. This keeps the v0.9 auth surface smaller while the patch series fills the remaining compatibility gap.
- The core now has an asyncio entry point and per-DVR task groups, but part of the event monitor still uses internal threads. Full removal of that threading layer is deferred so v0.9 can ship with the safer mixed model already tested.
- The core logs a soft warning around more than 10 DVRs. Larger setups may still work, but v0.9 does not display a UI scale warning or override control.
- Performance baseline tooling and the CI regression gate are not complete. A 10-DVR webhook stress path still needs follow-up before a latency gate is enabled.
- The main multi-DVR UI pieces have badges, including the wizard, switcher, and tabs. Secondary badge polish remains a patch-release follow-up.
- Mock DVR cluster tests are in place, but the real Channels DVR image is not yet part of CI. That lane is deferred because it needs license-backed setup work before it can run reliably for every build.
- The primary DVR display field remains `name`; a separate user-editable `display_name` field is deferred to avoid late UI and API churn.
- Legacy `CHANNELS_DVR_HOST` and `CHANNELS_DVR_PORT` settings still work with loud startup warnings. Full removal is deferred to v1.1 so existing deployments get a safer transition window.
- Debug bundles and zero-telemetry behavior are implemented, and a user-supplied Sentry or GlitchTip DSN can be saved and masked, but no crash-reporting client is wired in v0.9. The default remains no phone-home telemetry.
- The shipped Helm chart is single replica only because ChannelWatch uses shared writable state under `/config`. Optional Ingress is available, and local `helm lint` plus default/enabled template checks passed for the v0.9 release.

## [0.8.0] - 2026-06-19

### Added

- Add API key authentication for backend endpoints, with automatic key generation on first startup and a regeneration endpoint.
- Add live Diagnostics logs with search, level filters, pause and resume, copy, download, and configurable line counts.
- Add global notification rate limiting with configurable count and time window, defaulting to 20 notifications per 5 minutes.
- Add session state persistence so active sessions and cooldown timers survive container restarts.
- Add a settings migration framework that upgrades v0.7 configs to the v0.8 schema with backups.
- Add SSRF protection and safe URL redaction for outbound image fetches and notification logs.
- Add rich stream details from the DVR API, including devices, channels, recordings, images, and dashboard subtitles.
- Add Docker health check support through `/api/health` and a Dockerfile `HEALTHCHECK`.
- Add Diagnostics actions for Run All Tests, granular recording event tests, health checks, diagnostic export, and activity history clearing.
- Add hash-based routing with browser history support and deep links into settings tabs.
- Add a restart overlay with health polling, elapsed timer, retry, reload, and API key refresh after recovery.
- Add activity and recording detail dialogs with structured fields and artwork.
- Add `DVRConnection` and per-DVR activity fields as groundwork for multi-DVR support.

### Changed

- Split the dashboard status overview into focused cards, timeline, status, activity, and recording components.
- Record activity independently from notification delivery so dashboard history remains complete when alerts are disabled.
- Add master toggles for alert types while preserving internal activity logging.
- Make the channel watching alert cooldown configurable instead of hardcoded.
- Query active streams directly from the DVR API instead of reading `/config/stream_count.txt`.
- Show upcoming recording images and timezone-aware dates.
- Expand settings with collapsible alert sections, rate limiter controls, timing controls, display image preferences, and cache TTL bounds.
- Use UTC-aware timestamps across backend and activity history paths for consistent container behavior.
- Make activity history reads and writes thread-safe.
- Let the app start without a configured notification provider so users can run dashboard-only mode or configure notifications later.
- Support `TZ` through an environment variable as well as the config file.
- Improve accessibility with sidebar `aria-label` values and pinch-zoom support.
- Switch the production image from Alpine to Debian slim with a dedicated Python dependency builder stage.
- Generate supervisord credentials at container start instead of baking shared defaults into the image.
- Update Compose examples with `init: true`, optional environment settings, and bridge-mode guidance.

### Removed

- Remove the dedicated Pushover provider from the default provider registry. Pushover delivery now goes through Apprise.
- Remove `sseclient-py` from Python requirements.
- Remove unused frontend packages `date-fns` and `sonner`.
- Remove the deprecated Docker Compose `version` key.
- Stop using `/config/stream_count.txt` as the source of active stream counts.

### Fixed

- Fix event statistics double-counting that inflated total event counts.
- Fix a disk-space alert `AttributeError` when cooldown log time was read before initialization.
- Fix session data loss when notification delivery failed.
- Fix recording event activity gaps when sub-alert types were disabled.
- Fix settings saves that silently dropped the schema version field.
- Fix light mode readability in the About section.
- Fix Docker bridge-mode troubleshooting by warning when localhost-style DVR hosts fail from a container.

### Security

- Require `X-API-Key` for protected API routes while keeping ping, health, and settings reads available for bootstrapping.
- Mask sensitive settings fields such as API keys and webhook tokens in settings responses.
- Redact notification credentials before writing URLs to logs.
- Validate outbound image URLs to block private IPs, loopback addresses, cloud metadata hosts, and non-HTTP schemes.
- Add security headers to responses and lock down CORS defaults.

## [0.7.0] - 2025-05-01

### Added

- Establish the v0.7 release line for the Dockerized ChannelWatch monitor, UI, and notification workflow.
- Provide the single-DVR configuration model that later v0.8 migrations upgrade into a versioned settings schema.
- Include core alert coverage for channel watching, VOD watching, disk space, and recording events.
- Include the original dashboard, settings, diagnostics, and about pages used as the baseline for the v0.8 UI refresh.

### Changed

- Document the pre-v0.8 deployment path around Docker Compose, `/config/settings.json`, Channels DVR host and port settings, and notification provider setup.

### Security

- Carry forward the project security policy and dependency security updates that existed before the v0.8 hardening work.

[Unreleased]: https://github.com/CoderLuii/ChannelWatch/compare/v1.7.2...HEAD
[1.7.2]: https://github.com/CoderLuii/ChannelWatch/compare/v1.7.1...v1.7.2
[1.7.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.9...v1.7.0
[1.6.9]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.8...v1.6.9
[1.6.8]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.7...v1.6.8
[1.6.7]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.6...v1.6.7
[1.6.6]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.5...v1.6.6
[1.6.5]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.4...v1.6.5
[1.6.4]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.3...v1.6.4
[1.6.3]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.2...v1.6.3
[1.6.2]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.1...v1.6.2
[1.6.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.6.0...v1.6.1
[1.6.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.5.3...v1.6.0
[1.5.3]: https://github.com/CoderLuii/ChannelWatch/compare/v1.5.2...v1.5.3
[1.5.2]: https://github.com/CoderLuii/ChannelWatch/compare/v1.5.1...v1.5.2
[1.5.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.4.5...v1.5.0
[1.4.5]: https://github.com/CoderLuii/ChannelWatch/compare/v1.4.4...v1.4.5
[1.4.4]: https://github.com/CoderLuii/ChannelWatch/compare/v1.4.3...v1.4.4
[1.4.3]: https://github.com/CoderLuii/ChannelWatch/compare/v1.4.2...v1.4.3
[1.4.2]: https://github.com/CoderLuii/ChannelWatch/compare/v1.4.1...v1.4.2
[1.4.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.2.1...v1.3.0
[1.2.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.2.0...v1.2.1
[1.2.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.1.3...v1.2.0
[1.1.3]: https://github.com/CoderLuii/ChannelWatch/compare/v1.1.2...v1.1.3
[1.1.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.9...v1.1.0
[1.0.9]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.8...v1.0.9
[1.0.8]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.7...v1.0.8
[1.0.7]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.6...v1.0.7
[1.0.6]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.5...v1.0.6
[1.0.5]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.4...v1.0.5
[1.0.4]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.3...v1.0.4
[1.0.3]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.2...v1.0.3
[1.0.2]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/CoderLuii/ChannelWatch/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.19...v1.0.0
[0.9.19]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.18...v0.9.19
[0.9.18]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.17...v0.9.18
[0.9.17]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.16...v0.9.17
[0.9.16]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.15...v0.9.16
[0.9.15]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.14...v0.9.15
[0.9.14]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.13...v0.9.14
[0.9.13]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.12...v0.9.13
[0.9.12]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.11...v0.9.12
[0.9.11]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.10...v0.9.11
[0.9.10]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.9...v0.9.10
[0.9.9]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.8...v0.9.9
[0.9.8]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.7...v0.9.8
[0.9.7]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.6...v0.9.7
[0.9.6]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.5...v0.9.6
[0.9.5]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.4...v0.9.5
[0.9.4]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.3...v0.9.4
[0.9.3]: https://github.com/CoderLuii/ChannelWatch/compare/v0.9.2...v0.9.3
[0.9.2]: https://github.com/CoderLuii/ChannelWatch/releases/tag/v0.9.2
[0.9.1]: https://github.com/CoderLuii/ChannelWatch/releases/tag/v0.9.1
[0.9.0]: https://github.com/CoderLuii/ChannelWatch/releases/tag/v0.9.0
[0.8.0]: https://github.com/CoderLuii/ChannelWatch/releases/tag/v0.8
[0.7.0]: https://github.com/CoderLuii/ChannelWatch/releases/tag/v0.7

[1.1.2]: https://github.com/CoderLuii/ChannelWatch/compare/v1.1.1...v1.1.2
