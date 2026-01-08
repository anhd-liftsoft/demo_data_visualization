import plotly.graph_objects as go
from plotly.subplots import make_subplots


class Chart:
    @staticmethod
    def create_candlestick_chart(df):
        """
        Create a candlestick chart from the provided data.

        Parameters:
        data (list of dict): A list where each dict contains 'open', 'high', 'low', 'close' values.

        Returns:
        str: A string representation of the candlestick chart.
        """
        candle_stick = go.Candlestick(
            x=df['open_time'],
            open=df['open'],
            high=df['high'],
            low=df['low'],
            close=df['close'],
            name='Price Movement Over Time'
        )

        volume_bar = go.Bar(
            x=df['open_time'],
            y=df['volume'],
            name='Trading Volume Over Time'
        )

        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            row_heights=[200, 50],
            vertical_spacing=0.2,
        )

        fig.add_trace(candle_stick, row=1, col=1)
        fig.add_trace(volume_bar, row=2, col=1)
        fig.update_yaxes(title_text="Price", row=1, col=1, fixedrange=False)
        fig.update_yaxes(title_text="Volume", row=2, col=1)
        fig.update_xaxes(title_text="Time", row=2, col=1)

        fig.update_layout(title='OHLCV with EMA and Volume', height=600)

        return fig.to_html(full_html=False)
