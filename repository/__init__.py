import os

import autoconfig
import changelogs
import events
import serverinfo
import sync


def parse(base_path: str, protocol: str, parseAutoconf: bool = True, parseServerinfo: bool = True,
          parseEvents: bool = False, parseChangelog: bool = True, parseSync: bool = True):
    x = dict()
    if parseAutoconf:
        autoconf_path = os.path.join(base_path, "autoconfig")
        autoconf = autoconfig.parse(autoconf_path, protocol)
        x["autoconf"] = autoconf
    if parseServerinfo:
        serverinfo_path = os.path.join(base_path, "serverinfo")
        serverinf = serverinfo.parse(serverinfo_path)
        x["serverinfo"] = serverinf
    if parseChangelog:
        changelog_path = os.path.join(base_path, "changelogs")
        changelog = changelogs.parse(changelog_path)
        x["changelog"] = changelog
    if parseSync:
        sync_path = os.path.join(base_path, "sync")
        syn = sync.parse(sync_path)
        x["sync"] = syn

    if parseEvents:
        event_path = os.path.join(base_path, "events")
        eventc = events.parse(event_path)
        x["events"] = eventc

    return x
