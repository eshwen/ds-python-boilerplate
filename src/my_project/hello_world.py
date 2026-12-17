"""Test file."""

import polars as pl


def hello_world() -> str:
    """Returns "Hello World!" when called.

    Returns:
        str: The string 'Hello world!'.

    Example:
        ```python
        >>> hello_world()
        'Hello World!'
        ```

    Note:
        This is an example of a note.

    Warning:
        This is an example of a warning.

    """
    return "Hello World!"


def do_a_dataframe_thing(df: pl.DataFrame, mask: pl.Series | None = None) -> pl.DataFrame:
    """An example of documentation with references to external libraries.

    Args:
        df: Input dataframe.
        mask: Boolean mask selecting the rows to keep.

    See Also:
        An explicit reference to a method: [polars.LazyFrame.filter][].
        Or another: [polars.LazyFrame.collect][].

    Returns:
         A dataframe with some magical operation applied to it.

    """
    if mask is not None and not mask.is_empty():
        return df.lazy().filter(mask).collect()
    return df
