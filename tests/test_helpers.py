import os
from pathlib import Path

from iosoccer_troubleshooter_ttk import (
    BORDERLESS_PARAMS,
    COMMON_SAFE_PARAMS,
    LAUNCH_PARAM_CLIPBOARD_TEXT,
    REGISTRY_DISPLAY_PATH,
    REGISTRY_SUBKEY_PATH,
    cfg_template_candidates,
    extract_vdf_value,
    is_safe_iosoccer_install_dir,
    read_text_file,
    read_text_with_encoding,
)


def test_registry_paths_use_single_backslashes() -> None:
    assert REGISTRY_SUBKEY_PATH == r"Software\Valve\Source\iosoccer"
    assert "\\\\" not in REGISTRY_SUBKEY_PATH
    assert REGISTRY_DISPLAY_PATH.endswith(REGISTRY_SUBKEY_PATH)
    assert "\\\\" not in REGISTRY_DISPLAY_PATH


def test_safe_install_dir_requires_steamapps_common_iosoccer() -> None:
    assert is_safe_iosoccer_install_dir(r"C:\Steam\steamapps\common\IOSoccer")
    assert is_safe_iosoccer_install_dir("/games/steamapps/common/iosoccer")
    assert not is_safe_iosoccer_install_dir(r"C:\Steam\steamapps\IOSoccer")
    assert not is_safe_iosoccer_install_dir(r"C:\common\steamapps\IOSoccer")
    assert not is_safe_iosoccer_install_dir(r"C:\Steam\steamapps\common\OtherGame")
    assert not is_safe_iosoccer_install_dir(r"C:\IOSoccer")


def test_cfg_template_candidates_prefer_game_default() -> None:
    install_dir = os.path.join("SteamLibrary", "steamapps", "common", "IOSoccer")
    candidates = cfg_template_candidates(install_dir)
    assert candidates[0].endswith(os.path.join("iosoccer", "cfg", "config_default.cfg"))
    assert candidates[1].endswith(os.path.join("cfg", "config_default.cfg"))
    assert cfg_template_candidates(None) == []


def test_extract_vdf_value_reads_quoted_keys() -> None:
    text = '"AppState"\n{\n\t"appid"\t\t"673560"\n\t"installdir"\t\t"IOSoccer"\n}\n'
    assert extract_vdf_value(text, "appid") == "673560"
    assert extract_vdf_value(text, "installdir") == "IOSoccer"
    assert extract_vdf_value(text, "missing") is None


def test_read_text_file_does_not_misdecode_cp1252_as_utf16(tmp_path: Path) -> None:
    path = tmp_path / "config.cfg"
    path.write_bytes("playername \"José\"".encode("cp1252"))
    assert "José" in read_text_file(str(path))
    content, encoding = read_text_with_encoding(str(path))
    assert "José" in content
    assert encoding == "cp1252"


def test_read_text_file_supports_utf16_bom(tmp_path: Path) -> None:
    path = tmp_path / "libraryfolders.vdf"
    path.write_bytes('"path" "D:\\\\SteamLibrary"'.encode("utf-16"))
    assert "SteamLibrary" in read_text_file(str(path))


def test_copied_launch_params_are_not_concatenated() -> None:
    assert COMMON_SAFE_PARAMS in LAUNCH_PARAM_CLIPBOARD_TEXT
    assert BORDERLESS_PARAMS in LAUNCH_PARAM_CLIPBOARD_TEXT
    mixed = f"{COMMON_SAFE_PARAMS} {BORDERLESS_PARAMS}"
    assert mixed not in LAUNCH_PARAM_CLIPBOARD_TEXT
