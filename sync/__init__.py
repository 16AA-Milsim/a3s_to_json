from anytree.exporter import DictExporter

import LocalFile
import JDeserialize


def getInstDecls(s: str) -> str:
    return JDeserialize.findblock(s, "instance dump")


def parse_jd(deserialize_raw: str) -> dict:
    instDecl = getInstDecls(deserialize_raw)

    SyncTreeLeafs = JDeserialize.GetAllInstancesOfType(instDecl, "repository.SyncTreeLeaf")
    SyncTreeDirs = JDeserialize.GetAllInstancesOfType(instDecl, "repository.SyncTreeDirectory")

    tree = JDeserialize.BuildTree(SyncTreeDirs, SyncTreeLeafs)

    # print(RenderTree(tree))

    di = DictExporter().export(tree)

    return di


def parse(path: str) -> dict:
    file_path = LocalFile.open_local_a3s(path)
    deserialize_raw = JDeserialize.Deserialize(file_path)
    autoconfig = parse_jd(deserialize_raw)

    LocalFile.cleanup_temp(file_path)
    return autoconfig
