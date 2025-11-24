import re

import LocalFile
import JDeserialize


def getInstDecls(s: str) -> str:
    return JDeserialize.findblock(s, "instance dump")


def _extract_hashmap(inst_dump: str) -> dict:
    # Map HashMap instance id -> list of string keys found in its annotations
    hm = {}
    for m in re.findall(r"(\[instance\s(0x[0-9a-f]{6}):\s0x[0-9a-f]{6}/java\.util\.HashMap(\n|.)+?\n\])", inst_dump):
        block = m[0]
        iid = m[1]
        keys = re.findall(r"\[String\s0x[0-9a-f]{6}:\s\"([^\"]+)\"\]", block)
        if keys:
            hm[iid] = keys
    return hm


def parse_jd(deserialize_raw: str) -> dict:
    instDecl = getInstDecls(deserialize_raw)

    # Find any domain instances whose class name contains 'Event'
    search_re = r"(\[instance\s0x[0-9a-f]{6}:\s0x[0-9a-f]{6}\/fr\.soe\.a3s\.domain\..*Event\w*\s*\n(\n|.)+?\n\])"
    matches = re.findall(search_re, instDecl)

    # Pre-extract HashMap contents so we can resolve addon lists
    hashmap_contents = _extract_hashmap(instDecl)

    events_map = dict()

    for match in matches:
        block = match[0]
        inxv = dict()
        class_short = None
        # Try to capture addonNames pointer id from the raw block
        addon_ptr = None
        ap = re.search(r"addonNames:\s+r(0x[0-9a-f]{6})", block)
        if ap:
            addon_ptr = ap.group(1)
        for line in block.split("\n"):
            line_info = JDeserialize.GetLineTypeNameAndValue(line)
            if line_info is None:
                continue

            itype, name, value = line_info

            if itype == JDeserialize.IType.FIELD_DATA or itype == JDeserialize.IType.INSTANCE_DESC:
                continue

            if itype == JDeserialize.IType.INSTANCE:
                # name is short class name, value is instance id
                class_short = name
            inxv[name] = value

        # Prefer using the instance id as stable key
        key = None
        if class_short and class_short in inxv:
            key = inxv[class_short]
        # Fallback key if unexpected format
        if key is None:
            key = f"event_{len(events_map) + 1}"

        # Attach resolved mods list if available
        if addon_ptr and addon_ptr in hashmap_contents:
            inxv["mods"] = hashmap_contents[addon_ptr]

        events_map[key] = inxv

    return {"EVENTS": events_map}


def parse(path: str) -> dict:
    file_path = LocalFile.open_local_a3s(path)
    deserialize_raw = JDeserialize.Deserialize(file_path)
    autoconfig = parse_jd(deserialize_raw)

    LocalFile.cleanup_temp(file_path)
    return autoconfig
