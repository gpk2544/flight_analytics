import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from dash import html, dcc, Input, Output
from sqlalchemy import text

from database import engine


# =========================================================
# DATABASE HELPER
# =========================================================

def load_data(query, params=None):
    """
    Retrieves already-aggregated SQL results.

    All analytical calculations remain in MySQL.
    Python is only responsible for visualization.
    """

    return pd.read_sql(
        text(query),
        engine,
        params=params or {}
    )


# =========================================================
# FILTER HELPER
# =========================================================

def build_filter(airline, month_range):

    conditions = []
    params = {}

    # -----------------------------------------------------
    # AIRLINE FILTER
    # -----------------------------------------------------

    if airline and "ALL" not in airline:

        airline_params = []

        for i, code in enumerate(airline):

            param_name = f"airline_{i}"

            airline_params.append(
                f":{param_name}"
            )

            params[param_name] = code

        conditions.append(
            "airline_code IN ("
            + ", ".join(airline_params)
            + ")"
        )

    # -----------------------------------------------------
    # MONTH FILTER
    # -----------------------------------------------------

    if month_range:

        conditions.append(
            """
            month BETWEEN
            :month_start
            AND
            :month_end
            """
        )

        params["month_start"] = month_range[0]
        params["month_end"] = month_range[1]

    # -----------------------------------------------------
    # WHERE CLAUSE
    # -----------------------------------------------------

    if conditions:

        where_clause = (
            "WHERE "
            + " AND ".join(conditions)
        )

    else:

        where_clause = ""

    return where_clause, params


# =========================================================
# DASHBOARD LAYOUT
# =========================================================

def layout():

    return html.Div(

        className="dashboard-container",

        children=[

            # =================================================
            # HEADER
            # =================================================

            html.Div(

                className="page-header",

                children=[

                    html.H1(
                        "Airline Performance",
                        className="page-title"
                    ),

                    html.P(
                        "Compare airline reliability, flight volume, "
                        "monthly performance, and delay causes.",
                        className="page-subtitle"
                    )
                ]
            ),

            # =================================================
            # FILTERS
            # =================================================

            html.Div(

                className="filter-bar",

                children=[

                    # -----------------------------------------
                    # AIRLINE
                    # -----------------------------------------

                    html.Div(

                        className="filter-item",

                        children=[

                            html.Label(
                                "Airline",
                                className="filter-label"
                            ),

                            dcc.Dropdown(

                                id="airline-performance-filter",

                                placeholder="Select airline(s)",

                                multi=True,

                                clearable=True,

                                className="dashboard-dropdown"
                            )
                        ]
                    ),

                    # -----------------------------------------
                    # MONTH
                    # -----------------------------------------

                    html.Div(

                        className="filter-item",

                        children=[

                            html.Label(
                                "Month",
                                className="filter-label"
                            ),

                            dcc.RangeSlider(

                                id="airline-month-filter",

                                min=1,
                                max=12,
                                step=1,

                                value=[1, 12],

                                marks={
                                    1: "Jan",
                                    2: "Feb",
                                    3: "Mar",
                                    4: "Apr",
                                    5: "May",
                                    6: "Jun",
                                    7: "Jul",
                                    8: "Aug",
                                    9: "Sep",
                                    10: "Oct",
                                    11: "Nov",
                                    12: "Dec"
                                },

                                allowCross=False,

                                tooltip={
                                    "placement": "bottom",
                                    "always_visible": False
                                }
                            )
                        ]
                    )
                ]
            ),

            # =================================================
            # CHART 1
            # AIRLINE PERFORMANCE MATRIX
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airline Performance Matrix",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airline-performance-matrix",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),

            # =================================================
            # CHART 2
            # AIRLINE RELIABILITY RANKING
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airline Reliability Ranking",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airline-reliability-ranking",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),

            # =================================================
            # CHART 3
            # FLIGHT VOLUME VS RELIABILITY
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Flight Volume vs Reliability",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airline-volume-reliability",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),

            # =================================================
            # CHART 4
            # MONTHLY AIRLINE PERFORMANCE
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Monthly Airline Performance",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airline-monthly-performance",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),

            # =================================================
            # CHART 5
            # AIRLINE DELAY CAUSE PROFILE
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airline Delay Cause Profile",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airline-delay-cause-profile",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            )
        ]
    )


# =========================================================
# CALLBACKS
# =========================================================

def register_callbacks(app):

    # =====================================================
    # AIRLINE FILTER OPTIONS
    # =====================================================

    @app.callback(

        Output(
            "airline-performance-filter",
            "options"
        ),

        Input(
            "airline-performance-filter",
            "id"
        )
    )
    def load_airline_options(_):

        query = """

            SELECT
                IATA_CODE AS airline_code,
                AIRLINE AS airline_name

            FROM airlines

            ORDER BY AIRLINE

        """

        df = load_data(query)

        options = [

            {
                "label": "All Airlines",
                "value": "ALL"
            }

        ]

        options.extend(

            [

                {
                    "label": row["airline_name"],
                    "value": row["airline_code"]
                }

                for _, row in df.iterrows()

            ]
        )

        return options


    # =====================================================
    # DEFAULT AIRLINE
    # =====================================================

    @app.callback(

        Output(
            "airline-performance-filter",
            "value"
        ),

        Input(
            "airline-performance-filter",
            "options"
        )
    )
    def set_default_airline(options):

        if options:

            return ["ALL"]

        return []


    # =====================================================
    # MAIN CALLBACK
    # =====================================================

    @app.callback(

        [

            Output(
                "airline-performance-matrix",
                "figure"
            ),

            Output(
                "airline-reliability-ranking",
                "figure"
            ),

            Output(
                "airline-volume-reliability",
                "figure"
            ),

            Output(
                "airline-monthly-performance",
                "figure"
            ),

            Output(
                "airline-delay-cause-profile",
                "figure"
            )
        ],

        [

            Input(
                "airline-performance-filter",
                "value"
            ),

            Input(
                "airline-month-filter",
                "value"
            )
        ]
    )
    def update_dashboard(

        airline,
        month_range

    ):

        # =================================================
        # FILTER
        # =================================================

        where_clause, params = build_filter(
            airline,
            month_range
        )


        # =================================================
        # AIRLINE NAMES
        # =================================================

        airline_names_query = """

            SELECT

                IATA_CODE AS airline_code,

                AIRLINE AS airline_name

            FROM airlines

        """

        airline_names_df = load_data(
            airline_names_query
        )


        # =================================================
        # CHART 1
        # AIRLINE PERFORMANCE MATRIX
        # =================================================

        matrix_query = f"""

            SELECT

                airline_code,

                SUM(total_flights)
                    AS total_flights,

                SUM(operated_flights)
                    AS operated_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                SUM(departure_delayed_flights)
                    AS departure_delayed_flights,

                SUM(cancelled_flights)
                    AS cancelled_flights,

                SUM(diverted_flights)
                    AS diverted_flights,

                SUM(delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS arrival_delay_rate,

                SUM(departure_delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS departure_delay_rate,

                SUM(cancelled_flights) * 100.0
                    / NULLIF(
                        SUM(total_flights),
                        0
                    )
                    AS cancellation_rate,

                SUM(sum_arrival_delay) * 1.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS avg_arrival_delay,

                SUM(sum_departure_delay) * 1.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS avg_departure_delay

            FROM dashboard_airlines

            {where_clause}

            GROUP BY
                airline_code

            ORDER BY
                arrival_delay_rate

        """

        matrix_df = load_data(
            matrix_query,
            params
        )

        matrix_df = matrix_df.merge(
            airline_names_df,
            on="airline_code",
            how="left"
        )


        # -------------------------------------------------
        # HEATMAP DATA
        # -------------------------------------------------

        matrix_metrics = [

            "arrival_delay_rate",
            "departure_delay_rate",
            "cancellation_rate",
            "avg_arrival_delay",
            "avg_departure_delay"

        ]

        matrix_labels = [

            "Arrival Delay %",
            "Departure Delay %",
            "Cancellation %",
            "Avg Arrival Delay",
            "Avg Departure Delay"

        ]

        heatmap_df = matrix_df[
            [
                "airline_name"
            ]
            + matrix_metrics
        ].copy()

        heatmap_df = heatmap_df.set_index(
            "airline_name"
        )

        heatmap_df.columns = matrix_labels


        matrix_fig = go.Figure(

            data=go.Heatmap(

                z=heatmap_df.values,

                x=heatmap_df.columns,

                y=heatmap_df.index,

                hovertemplate=
                    "<b>%{y}</b><br>"
                    "%{x}: %{z:.2f}<extra></extra>",

                colorbar=dict(
                    title="Value"
                )
            )
        )

        matrix_fig.update_layout(

            xaxis_title=None,

            yaxis_title=None,

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 2
        # RELIABILITY RANKING
        # =================================================

        ranking_query = f"""

            SELECT

                airline_code,

                SUM(total_flights)
                    AS total_flights,

                SUM(operated_flights)
                    AS operated_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                (
                    SUM(operated_flights)
                    -
                    SUM(delayed_flights)
                ) * 100.0

                / NULLIF(
                    SUM(operated_flights),
                    0
                )

                    AS on_time_rate

            FROM dashboard_airlines

            {where_clause}

            GROUP BY
                airline_code

            HAVING
                SUM(operated_flights) >= 1000

            ORDER BY
                on_time_rate DESC

        """

        ranking_df = load_data(
            ranking_query,
            params
        )

        ranking_df = ranking_df.merge(

            airline_names_df,

            on="airline_code",

            how="left"
        )


        ranking_fig = px.bar(

            ranking_df,

            x="on_time_rate",

            y="airline_name",

            orientation="h",

            text="on_time_rate",

            labels={
                "on_time_rate": "On-Time Rate (%)",
                "airline_name": "Airline"
            }
        )

        ranking_fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        ranking_fig.update_layout(

            yaxis={
                "categoryorder": "total ascending"
            },

            xaxis_ticksuffix="%",

            margin=dict(
                l=20,
                r=40,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 3
        # VOLUME VS RELIABILITY
        # =================================================

        scatter_query = f"""

            SELECT

                airline_code,

                SUM(total_flights)
                    AS total_flights,

                SUM(operated_flights)
                    AS operated_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                SUM(cancelled_flights)
                    AS cancelled_flights,

                SUM(delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS arrival_delay_rate,

                (
                    SUM(operated_flights)
                    -
                    SUM(delayed_flights)
                ) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS on_time_rate,

                SUM(cancelled_flights) * 100.0
                    / NULLIF(
                        SUM(total_flights),
                        0
                    )
                    AS cancellation_rate

            FROM dashboard_airlines

            {where_clause}

            GROUP BY
                airline_code

        """

        scatter_df = load_data(
            scatter_query,
            params
        )

        scatter_df = scatter_df.merge(

            airline_names_df,

            on="airline_code",

            how="left"
        )


        scatter_fig = px.scatter(

            scatter_df,

            x="operated_flights",

            y="on_time_rate",

            size="total_flights",

            color="airline_name",

            hover_name="airline_name",

            hover_data={

                "operated_flights": ":,",

                "total_flights": ":,",

                "on_time_rate": ":.2f",

                "arrival_delay_rate": ":.2f",

                "cancellation_rate": ":.2f"

            },

            labels={

                "operated_flights":
                    "Operated Flights",

                "on_time_rate":
                    "On-Time Rate (%)",

                "airline_name":
                    "Airline"

            }
        )

        scatter_fig.update_yaxes(
            ticksuffix="%"
        )

        scatter_fig.update_layout(

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 4
        # MONTHLY AIRLINE PERFORMANCE
        # =================================================

        monthly_query = f"""

            SELECT

                airline_code,

                month,

                SUM(operated_flights)
                    AS operated_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                SUM(departure_delayed_flights)
                    AS departure_delayed_flights,

                SUM(delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS arrival_delay_rate,

                SUM(departure_delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS departure_delay_rate

            FROM dashboard_airlines

            {where_clause}

            GROUP BY

                airline_code,

                month

            ORDER BY

                month

        """

        monthly_df = load_data(
            monthly_query,
            params
        )


        monthly_df = monthly_df.merge(

            airline_names_df,

            on="airline_code",

            how="left"
        )


        month_names = {

            1: "January",
            2: "February",
            3: "March",
            4: "April",
            5: "May",
            6: "June",
            7: "July",
            8: "August",
            9: "September",
            10: "October",
            11: "November",
            12: "December"

        }


        monthly_df["month_name"] = (
            monthly_df["month"]
            .map(month_names)
        )


        monthly_fig = px.line(

            monthly_df,

            x="month_name",

            y="arrival_delay_rate",

            color="airline_name",

            markers=True,

            labels={

                "month_name": "Month",

                "arrival_delay_rate":
                    "Arrival Delay Rate (%)",

                "airline_name":
                    "Airline"

            }
        )


        monthly_fig.update_yaxes(
            ticksuffix="%"
        )


        monthly_fig.update_layout(

            hovermode="x unified",

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 5
        # AIRLINE DELAY CAUSE PROFILE
        # =================================================

        cause_query = f"""

            SELECT

                airline_code,

                SUM(air_system_delay)
                    AS air_system_delay,

                SUM(security_delay)
                    AS security_delay,

                SUM(airline_delay)
                    AS airline_delay,

                SUM(late_aircraft_delay)
                    AS late_aircraft_delay,

                SUM(weather_delay)
                    AS weather_delay

            FROM dashboard_airlines

            {where_clause}

            GROUP BY
                airline_code

        """


        cause_df = load_data(

            cause_query,

            params
        )


        cause_df = cause_df.merge(

            airline_names_df,

            on="airline_code",

            how="left"
        )


        # -------------------------------------------------
        # RESHAPE ALREADY-AGGREGATED SQL RESULTS
        # FOR PLOTTING ONLY
        # -------------------------------------------------

        cause_df = cause_df.rename(

            columns={

                "air_system_delay":
                    "Air System",

                "security_delay":
                    "Security",

                "airline_delay":
                    "Airline",

                "late_aircraft_delay":
                    "Late Aircraft",

                "weather_delay":
                    "Weather"

            }
        )


        cause_df = cause_df.melt(

            id_vars=[
                "airline_code",
                "airline_name"
            ],

            value_vars=[
                "Air System",
                "Security",
                "Airline",
                "Late Aircraft",
                "Weather"
            ],

            var_name="delay_cause",

            value_name="delay_minutes"

        )


        cause_fig = px.bar(

            cause_df,

            x="airline_name",

            y="delay_minutes",

            color="delay_cause",

            barmode="stack",

            labels={

                "airline_name":
                    "Airline",

                "delay_minutes":
                    "Total Delay Minutes",

                "delay_cause":
                    "Delay Cause"

            }
        )


        cause_fig.update_layout(

            xaxis_title=None,

            yaxis_title="Total Delay Minutes",

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # RETURN ALL FIVE FIGURES
        # =================================================

        return (

            matrix_fig,

            ranking_fig,

            scatter_fig,

            monthly_fig,

            cause_fig

        )