import LocalFile
import JDeserialize


def getInstDecls(s: str) -> str:
    return JDeserialize.findblock(s, "instance dump")


def _detect_url_conf(instDecl: str) -> dict:
    # Try known URL configuration types; order loosely by commonality
    candidates = ["Http", "Https", "Ftp", "Sftp"]
    for t in candidates:
        try:
            d = JDeserialize.GetInstanceAsDictWOIDesc(instDecl, t)
            if d:
                return d
        except AttributeError:
            # instance not found; try next
            continue
    return {}


def parse_jd(deserialize_raw: str) -> dict:
    instDecl = getInstDecls(deserialize_raw)

    autoconfig = dict()
    # Auto-detect fr.soe.a3s.domain URL configuration instance
    autoconfig["URL_CONF"] = _detect_url_conf(instDecl)

    fav_server = dict()
    try:
        fav_server = JDeserialize.GetInstanceAsDictWOIDesc(instDecl, "configration.FavoriteServer")
    except AttributeError as e:
        pass

    autoconfig["AUTO_CONFIG"] = JDeserialize.GetInstanceAsDictWOIDesc(instDecl, "repository.AutoConfig")

    autoconfig["FAV_SERVER"] = fav_server

    return autoconfig


def parse(path: str) -> dict:
    file_path = LocalFile.open_local_a3s(path)
    deserialize_raw = JDeserialize.Deserialize(file_path)
    autoconfig = parse_jd(deserialize_raw)

    LocalFile.cleanup_temp(file_path)
    return autoconfig
