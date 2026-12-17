import polars as pl
from polars.testing import assert_frame_equal

from my_project import hello_world


def test_hello_world():
    assert hello_world.hello_world() == "Hello World!"


def test_do_a_dataframe_thing():
    df_in = pl.DataFrame({"foo": ["bar", "baz"]})
    assert_frame_equal(hello_world.do_a_dataframe_thing(df_in), df_in)
    assert_frame_equal(hello_world.do_a_dataframe_thing(df_in, pl.Series(dtype=pl.Boolean)), df_in)
    assert_frame_equal(
        hello_world.do_a_dataframe_thing(df_in, pl.Series([True, False])),
        pl.DataFrame({"foo": ["bar"]}),
    )
