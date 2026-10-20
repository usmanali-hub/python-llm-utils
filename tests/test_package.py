import llm_utils


def test_version_is_exposed():
    assert llm_utils.__version__ == "0.1.0"
