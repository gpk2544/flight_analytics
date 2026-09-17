import pandas as pd
import plotly.express as px

from dash import html, dcc, Input, Output
from sqlalchemy import text

from database import engine


# =========================================================
# DATABASE HELPER
# =========================================================

def load_data(query, params=None):
    """
    Executes an analytical SQL query and returns
    the already-aggregated result to Python.

    Python does NOT perform analytical calculations.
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
    """
    Builds the SQL WHERE clause for:

    1. Airline
    2. Month range

    'ALL' means no airline filter.
    """

    conditions = []
    params = {}

    # -----------------------------------------------------
    # AIRLINE FILTER
    # -----------------------------------------------------

    if airline and airline != "ALL":

        conditions.append(
            "airline_code = :airline"
        )

        params["airline"] = airline

    # -----------------------------------------------------
    # MONTH FILTER
    #
    # IMPORTANT:
    # dashboard_overview contains 'month',
    # NOT 'month_number'.
    # -----------------------------------------------------

    if month_range:

        conditions.append(
            "month BETWEEN :month_start AND :month_end"
        )

        params["month_start"] = month_range[0]
        params["month_end"] = month_range[1]

    # -----------------------------------------------------
    # FINAL WHERE CLAUSE
    # -----------------------------------------------------

    if conditions:

        where_clause = (
            "WHERE " +
            " AND ".join(conditions)
        )

    else:

        where_clause = ""

    return where_clause, params


# =========================================================
# KPI CARD
# =========================================================

def kpi_card(title, value, subtitle=None):

    children = [

        html.Div(
            title,
            className="kpi-title"
        ),

        html.Div(
            value,
            className="kpi-value"
        )
    ]

    if subtitle:

        children.append(
            html.Div(
                subtitle,
                className="kpi-subtitle"
            )
        )

    return html.Div(
        children,
        className="kpi-card"
    )


# =========================================================
# DASHBOARD LAYOUT
# =========================================================
# =========================================================
# DASHBOARD LAYOUT
# =========================================================

def layout():

    return html.Div(
        className="dashboard-page",

        children=[

            # =================================================
            # PAGE HEADER
            # =================================================

            html.Div(
                className="page-header",

                children=[

                    html.Div(
                        className="page-header-content",

                        children=[

                            html.H1(
                                "Executive Overview",
                                className="page-title"
                            ),

                            html.P(
                                "A network-wide view of flight volume, "
                                "punctuality, outcomes, and delay causes.",
                                className="page-subtitle"
                            )
                        ]
                    )
                ]
            ),


            # =================================================
            # FILTER BAR
            # =================================================

            html.Div(
                className="filter-bar",

                children=[

                    # -----------------------------------------
                    # AIRLINE FILTER
                    # -----------------------------------------

                    html.Div(
                        className="filter-item",

                        children=[

                            html.Label(
                                "Airline",
                                className="filter-label"
                            ),

                            dcc.Dropdown(
                                id="overview-airline-filter",

                                placeholder="Select airline",

                                clearable=False,

                                className="dashboard-dropdown"
                            )
                        ]
                    ),


                    # -----------------------------------------
                    # MONTH FILTER
                    # -----------------------------------------

                    html.Div(
                        className="filter-item",

                        children=[

                            html.Label(
                                "Month",
                                className="filter-label"
                            ),

                            html.Div(
                                className="range-slider-container",

                                children=[

                                    dcc.RangeSlider(
                                        id="overview-month-filter",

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
                    )
                ]
            ),


            # =================================================
            # KPI SCORECARD
            # =================================================

            html.Div(
                id="overview-kpi-grid",
                className="kpi-grid"
            ),


            # =================================================
            # MAIN CHART GRID
            #
            # IMPORTANT:
            # All four charts are direct children of ONE grid.
            #
            # Desktop:
            #   Chart 1 | Chart 2
            #   Chart 3 | Chart 4
            #
            # Mobile:
            #   Chart 1
            #   Chart 2
            #   Chart 3
            #   Chart 4
            # =================================================

            html.Div(
                className="dashboard-chart-grid",

                children=[

                    # =================================================
                    # CHART 1
                    # MONTHLY FLIGHT VOLUME
                    # =================================================

                    html.Div(
                        className="chart-card",

                        children=[

                            html.Div(
                                className="chart-header",

                                children=[

                                    html.H3(
                                        "Monthly Flight Volume",
                                        className="chart-title"
                                    ),

                                    html.P(
                                        "Total scheduled flights across "
                                        "the selected months.",
                                        className="chart-description"
                                    )
                                ]
                            ),

                            dcc.Graph(
                                id="overview-flight-volume",

                                className="chart-graph",

                                config={
                                    "displayModeBar": False,
                                    "responsive": True
                                },

                                style={
                                    "width": "100%",
                                    "height": "420px"
                                }
                            )
                        ]
                    ),


                    # =================================================
                    # CHART 2
                    # ARRIVAL VS DEPARTURE DELAY RATE
                    # =================================================

                    html.Div(
                        className="chart-card",

                        children=[

                            html.Div(
                                className="chart-header",

                                children=[

                                    html.H3(
                                        "Monthly Arrival vs Departure Delay Rate",
                                        className="chart-title"
                                    ),

                                    html.P(
                                        "Percentage of operated flights "
                                        "delayed by more than 15 minutes.",
                                        className="chart-description"
                                    )
                                ]
                            ),

                            dcc.Graph(
                                id="overview-delay-rate",

                                className="chart-graph",

                                config={
                                    "displayModeBar": False,
                                    "responsive": True
                                },

                                style={
                                    "width": "100%",
                                    "height": "420px"
                                }
                            )
                        ]
                    ),


                    # =================================================
                    # CHART 3
                    # MONTHLY FLIGHT OUTCOME COMPOSITION
                    # =================================================

                    html.Div(
                        className="chart-card",

                        children=[

                            html.Div(
                                className="chart-header",

                                children=[

                                    html.H3(
                                        "Monthly Flight Outcome Composition",
                                        className="chart-title"
                                    ),

                                    html.P(
                                        "Monthly distribution of on-time, "
                                        "delayed, and cancelled flights.",
                                        className="chart-description"
                                    )
                                ]
                            ),

                            dcc.Graph(
                                id="overview-flight-outcome",

                                className="chart-graph",

                                config={
                                    "displayModeBar": False,
                                    "responsive": True
                                },

                                style={
                                    "width": "100%",
                                    "height": "420px"
                                }
                            )
                        ]
                    ),


                    # =================================================
                    # CHART 4
                    # DELAY CAUSE BREAKDOWN
                    # =================================================

                    html.Div(
                        className="chart-card",

                        children=[

                            html.Div(
                                className="chart-header",

                                children=[

                                    html.H3(
                                        "Delay Cause Breakdown",
                                        className="chart-title"
                                    ),

                                    html.P(
                                        "Total delay minutes attributed "
                                        "to each recorded cause.",
                                        className="chart-description"
                                    )
                                ]
                            ),

                            dcc.Graph(
                                id="overview-delay-causes",

                                className="chart-graph",

                                config={
                                    "displayModeBar": False,
                                    "responsive": True
                                },

                                style={
                                    "width": "100%",
                                    "height": "420px"
                                }
                            )
                        ]
                    )
                ]
            )
        ]
    )

# =========================================================
# CALLBACK REGISTRATION
# =========================================================

def register_callbacks(app):

    # =====================================================
    # LOAD AIRLINE FILTER OPTIONS
    # =====================================================

    @app.callback(

        Output(
            "overview-airline-filter",
            "options"
        ),

        Input(
            "overview-airline-filter",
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
            "overview-airline-filter",
            "value"
        ),

        Input(
            "overview-airline-filter",
            "options"
        )
    )
    def set_default_airline(options):

        if options:

            return "ALL"

        return None


    # =====================================================
    # MAIN DASHBOARD CALLBACK
    # =====================================================

    @app.callback(

        [

            Output(
                "overview-kpi-grid",
                "children"
            ),

            Output(
                "overview-flight-volume",
                "figure"
            ),

            Output(
                "overview-delay-rate",
                "figure"
            ),

            Output(
                "overview-flight-outcome",
                "figure"
            ),

            Output(
                "overview-delay-causes",
                "figure"
            )
        ],

        [

            Input(
                "overview-airline-filter",
                "value"
            ),

            Input(
                "overview-month-filter",
                "value"
            )
        ]
    )
    def update_dashboard(
        airline,
        month_range
    ):

        # =================================================
        # BUILD FILTER
        # =================================================

        where_clause, params = build_filter(
            airline,
            month_range
        )


        # =================================================
        # MONTHLY PERFORMANCE QUERY
        #
        # SQL performs all aggregation and rate calculations.
        # Python only receives the finished analytical result.
        # =================================================

        monthly_query = f"""

            SELECT

                month AS month_number,

                SUM(total_flights)
                    AS total_flights,

                SUM(operated_flights)
                    AS operated_flights,

                SUM(cancelled_flights)
                    AS cancelled_flights,

                SUM(on_time_flights)
                    AS on_time_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                SUM(departure_delayed_flights)
                    AS departure_delayed_flights,

                SUM(diverted_flights)
                    AS diverted_flights,

                SUM(sum_arrival_delay)
                    AS total_arrival_delay,

                SUM(sum_departure_delay)
                    AS total_departure_delay,

                /* -----------------------------------------
                   ARRIVAL DELAY RATE

                   Delayed operated flights /
                   operated flights
                   ----------------------------------------- */

                SUM(delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS arrival_delay_rate,

                /* -----------------------------------------
                   DEPARTURE DELAY RATE

                   Departure-delayed operated flights /
                   operated flights
                   ----------------------------------------- */

                SUM(departure_delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS departure_delay_rate,

                /* -----------------------------------------
                   CANCELLATION RATE

                   Cancelled flights /
                   all scheduled flights
                   ----------------------------------------- */

                SUM(cancelled_flights) * 100.0
                    / NULLIF(
                        SUM(total_flights),
                        0
                    )
                    AS cancellation_rate

            FROM dashboard_overview

            {where_clause}

            GROUP BY
                month

            ORDER BY
                month

        """

        monthly_df = load_data(
            monthly_query,
            params
        )


        # =================================================
        # MONTH NAMES
        #
        # Presentation only.
        # No analytical calculation.
        # =================================================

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
            monthly_df["month_number"]
            .map(month_names)
        )


        # =================================================
        # CHART 1
        # MONTHLY FLIGHT VOLUME
        # =================================================

        volume_fig = px.bar(

            monthly_df,

            x="month_name",

            y="total_flights",

            labels={
                "month_name": "Month",
                "total_flights": "Flights"
            },

            text_auto=".2s"
        )

        volume_fig.update_layout(

            hovermode="x unified",

            xaxis_title=None,

            yaxis_title="Flights",

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 2
        # ARRIVAL VS DEPARTURE DELAY RATE
        # =================================================

        delay_rate_df = monthly_df[
            [
                "month_name",
                "arrival_delay_rate",
                "departure_delay_rate"
            ]
        ].copy()

        delay_rate_df = delay_rate_df.rename(

            columns={

                "arrival_delay_rate":
                    "Arrival Delay Rate",

                "departure_delay_rate":
                    "Departure Delay Rate"
            }
        )

        delay_rate_long = delay_rate_df.melt(

            id_vars=[
                "month_name"
            ],

            var_name="Delay Type",

            value_name="Delay Rate"
        )

        delay_fig = px.line(

            delay_rate_long,

            x="month_name",

            y="Delay Rate",

            color="Delay Type",

            markers=True,

            labels={

                "month_name": "Month",

                "Delay Rate": "Rate (%)",

                "Delay Type": "Delay Type"
            }
        )

        delay_fig.update_yaxes(
            ticksuffix="%"
        )

        delay_fig.update_layout(

            hovermode="x unified",

            xaxis_title=None,

            yaxis_title="Delay Rate (%)",

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 3
        # MONTHLY FLIGHT OUTCOME COMPOSITION
        # =================================================

        outcome_df = monthly_df[
            [
                "month_name",
                "on_time_flights",
                "delayed_flights",
                "cancelled_flights"
            ]
        ].copy()

        outcome_df = outcome_df.rename(

            columns={

                "on_time_flights":
                    "On-Time",

                "delayed_flights":
                    "Delayed",

                "cancelled_flights":
                    "Cancelled"
            }
        )

        outcome_long = outcome_df.melt(

            id_vars=[
                "month_name"
            ],

            var_name="Outcome",

            value_name="Flights"
        )

        outcome_fig = px.bar(

            outcome_long,

            x="month_name",

            y="Flights",

            color="Outcome",

            barmode="stack",

            labels={

                "month_name": "Month",

                "Flights": "Flights",

                "Outcome": "Outcome"
            }
        )

        outcome_fig.update_layout(

            hovermode="x unified",

            xaxis_title=None,

            yaxis_title="Flights",

            margin=dict(
                l=20,
                r=20,
                t=30,
                b=20
            )
        )


        # =================================================
        # CHART 4
        # DELAY CAUSE BREAKDOWN
        #
        # SQL performs the SUM.
        # Python only converts the returned columns
        # into a Plotly-friendly structure.
        # =================================================

        cause_query = f"""

            SELECT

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

            FROM dashboard_overview

            {where_clause}

        """

        causes_raw_df = load_data(
            cause_query,
            params
        )


        causes_df = pd.DataFrame({

            "delay_cause": [

                "Air System",
                "Security",
                "Airline",
                "Late Aircraft",
                "Weather"
            ],

            "delay_minutes": [

                causes_raw_df.loc[
                    0,
                    "air_system_delay"
                ],

                causes_raw_df.loc[
                    0,
                    "security_delay"
                ],

                causes_raw_df.loc[
                    0,
                    "airline_delay"
                ],

                causes_raw_df.loc[
                    0,
                    "late_aircraft_delay"
                ],

                causes_raw_df.loc[
                    0,
                    "weather_delay"
                ]
            ]
        })

        # -------------------------------------------------
        # Sort only for visual presentation.
        #
        # The actual delay-minute totals were calculated
        # by SQL above.
        # -------------------------------------------------

        causes_df = causes_df.sort_values(
            "delay_minutes",
            ascending=False
        )


        causes_fig = px.bar(

            causes_df,

            x="delay_cause",

            y="delay_minutes",

            labels={

                "delay_cause":
                    "Delay Cause",

                "delay_minutes":
                    "Delay Minutes"
            },

            text_auto=".2s"
        )

        causes_fig.update_layout(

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
        # EXECUTIVE KPI QUERY
        # =================================================

        kpi_query = f"""

            SELECT

                SUM(total_flights)
                    AS total_flights,

                SUM(operated_flights)
                    AS operated_flights,

                SUM(cancelled_flights)
                    AS cancelled_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                SUM(departure_delayed_flights)
                    AS departure_delayed_flights,

                SUM(diverted_flights)
                    AS diverted_flights,

                SUM(sum_arrival_delay)
                    AS total_arrival_delay,

                SUM(sum_departure_delay)
                    AS total_departure_delay,

                SUM(sum_delay_recovery)
                    AS total_delay_recovery,

                /* -----------------------------------------
                   ARRIVAL DELAY RATE
                   ----------------------------------------- */

                SUM(delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS arrival_delay_rate,

                /* -----------------------------------------
                   DEPARTURE DELAY RATE
                   ----------------------------------------- */

                SUM(departure_delayed_flights) * 100.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS departure_delay_rate,

                /* -----------------------------------------
                   CANCELLATION RATE
                   ----------------------------------------- */

                SUM(cancelled_flights) * 100.0
                    / NULLIF(
                        SUM(total_flights),
                        0
                    )
                    AS cancellation_rate,

                /* -----------------------------------------
                   AVERAGE ARRIVAL DELAY
                   ----------------------------------------- */

                SUM(sum_arrival_delay) * 1.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS avg_arrival_delay,

                /* -----------------------------------------
                   AVERAGE DEPARTURE DELAY
                   ----------------------------------------- */

                SUM(sum_departure_delay) * 1.0
                    / NULLIF(
                        SUM(operated_flights),
                        0
                    )
                    AS avg_departure_delay

            FROM dashboard_overview

            {where_clause}

        """

        kpi_df = load_data(
            kpi_query,
            params
        )

        kpi = kpi_df.iloc[0]


        # =================================================
        # KPI CARDS
        # =================================================

        kpi_cards = [

            kpi_card(
                "Total Flights",
                f"{int(kpi['total_flights']):,}"
            ),

            kpi_card(
                "Operated Flights",
                f"{int(kpi['operated_flights']):,}"
            ),

            kpi_card(
                "Arrival Delay Rate",
                f"{kpi['arrival_delay_rate']:.2f}%"
            ),

            kpi_card(
                "Departure Delay Rate",
                f"{kpi['departure_delay_rate']:.2f}%"
            ),

            kpi_card(
                "Cancellation Rate",
                f"{kpi['cancellation_rate']:.2f}%"
            ),

            kpi_card(
                "Avg Arrival Delay",
                f"{kpi['avg_arrival_delay']:.2f} min"
            )
        ]


        # =================================================
        # RETURN EVERYTHING
        # =================================================

        return (

            kpi_cards,

            volume_fig,

            delay_fig,

            outcome_fig,

            causes_fig
        )