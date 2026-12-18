Jellyfin
========

This guide covers how to point `Jellyfin`_ at the media that ``ytdl-sub`` downloads and
how new downloads get picked up. It assumes you already have ``ytdl-sub`` running and
downloading subscriptions; if not, start with :doc:`getting_started/index`.

.. _`Jellyfin`: https://jellyfin.org/


Use the Jellyfin presets
------------------------

The :doc:`prebuilt presets <../prebuilt_presets/index>` come in a variant for each media
player. Use the ``Jellyfin`` variants. They write the files and NFO tags that Jellyfin
reads. Pick the preset and the Jellyfin library content type together:

.. list-table::
   :header-rows: 1
   :widths: 35 35 30

   * - Media
     - Preset
     - Jellyfin library content type
   * - A channel or playlist as a TV show, seasons by upload year
     - ``Jellyfin TV Show by Date``
     - Shows
   * - One or more URLs as a TV show, each URL its own season
     - ``Jellyfin TV Show Collection``
     - Shows
   * - Music videos
     - ``Jellyfin Music Videos``
     - Music Videos

Set the directory the presets download into with an override in your subscription file,
and use that same directory as the library folder in Jellyfin below:

.. code-block:: yaml
  :caption: subscriptions.yaml

  __preset__:
    overrides:
      tv_show_directory: "/media/youtube"

  Jellyfin TV Show by Date:
    = Science:
      "Garage Science": "https://www.youtube.com/@garagescience"

Music video presets use ``music_video_directory`` the same way.


What ``ytdl-sub`` writes
------------------------

For each subscription, the TV show presets write a show folder with a season folder per
season, and place these files next to every video:

.. code-block:: text

  /media/youtube/
  └── Garage Science/
      ├── tvshow.nfo
      └── Season 2020/
          ├── s2020.e080701 - Video title.mp4
          ├── s2020.e080701 - Video title.nfo
          ├── s2020.e080701 - Video title-thumb.jpg
          └── s2020.e080701 - Video title.info.json

(``Jellyfin TV Show by Date`` also writes a show-level ``poster.jpg`` and ``fanart.jpg``
from the channel's avatar and banner when they are available.)

The ``tvshow.nfo`` and per-episode ``.nfo`` files are what matter to Jellyfin. The
episode NFO carries the season number, episode number, title, description, genre,
content rating and air date, so Jellyfin does not have to guess them from the file
name. The ``Jellyfin TV Show by Date`` preset uses the upload year as the season number
by default, so season folders are named like ``Season 2020``, and Jellyfin shows them as
that season number.

Jellyfin's own `TV show`_ and `NFO`_ documentation describe the file naming and the
supported tags in detail.

.. _`TV show`: https://jellyfin.org/docs/general/server/media/shows/
.. _`NFO`: https://jellyfin.org/docs/general/server/metadata/nfo/


Create the library in Jellyfin
------------------------------

#. In the Jellyfin web interface, open the dashboard and go to **Libraries**, then click
   **Add Media Library**.
#. Set **Content type** to **Shows** for the TV show presets, or **Music Videos** for the
   music video presets.
#. Give the library a **Display name** and add the folder you set as
   ``tv_show_directory`` (or ``music_video_directory``) as a library folder.
#. Under **Library Settings**, check **Enable real time monitoring** if you want new
   files picked up as soon as they appear (see :ref:`below
   <guides/jellyfin:getting new downloads into jellyfin>`).
#. Leave **Nfo** enabled under **Metadata readers**. Jellyfin reads local NFO files by
   default, and local metadata has priority over metadata from internet providers.

Internet metadata providers are optional for these libraries. Jellyfin only uses a lower
priority metadata downloader to fill in information that is still missing, so a TV show
whose name happens to match an unrelated series can end up with that series' artwork or
overview where ``ytdl-sub`` did not provide one. If that happens, turn off the metadata
downloaders and image fetchers for the library. ``ytdl-sub`` already supplies the show
metadata through its NFO files. Music Videos libraries have no internet metadata
providers by default.


Getting new downloads into Jellyfin
-----------------------------------

``ytdl-sub`` only writes files; it does not tell Jellyfin about them. Jellyfin picks
new files up in one of these ways:

- **Real time monitoring.** With **Enable real time monitoring** turned on for the
  library, Jellyfin processes file changes immediately "on supported file systems". If
  new files are not noticed, rely on the scheduled scan below.
- **The scheduled library scan.** Jellyfin's **Scan Media Library** scheduled task
  (dashboard, **Scheduled Tasks**) runs every 12 hours by default. You can change that
  schedule to match how often your subscriptions run.
- **Scanning manually.** Use **Scan All Libraries** in the dashboard.


Community tools
---------------

These are maintained separately from ``ytdl-sub``:

- `ytdl-sub Manager <https://github.com/ninjapanzer/jellyfin-ytdl-sub-plugin>`_ is a
  Jellyfin dashboard plugin for a ``ytdl-sub`` install on the same server. It edits the
  subscription file from a table, starts a run, shows run status, and uploads YouTube
  cookies.
