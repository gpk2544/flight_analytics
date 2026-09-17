import pandas as pd
import plotly.express as px

from dash import html, dcc, Input, Output
from sqlalchemy import text

from database import engine


# =========================================================
# HELPER
# =========================================================

def load_data(query, params=None):

    return pd.read_sql(
        text(query),
        engine,
        params=params
    )

# =========================================================
# FILTER BUILDER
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
    # FINAL WHERE CLAUSE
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
# LAYOUT
# =========================================================

def layout():

    return html.Div(

        [

            # =================================================
            # PAGE HEADER
            # =================================================

            html.Div(
                [

                    html.H1(
                        "Delays & Cancellations",
                        className="page-title"
                    ),

                    html.P(
                        "Understanding the causes and impact of flight disruptions",
                        className="page-subtitle"
                    )

                ],
                className="page-header"
            ),


            # =================================================
            # FILTERS
            # =================================================

            html.Div(

                [

                    # -----------------------------------------
                    # AIRLINE FILTER
                    # -----------------------------------------

                    html.Div(

                        [

                            html.Label(
                                "Airline",
                                className="filter-label"
                            ),

                            dcc.Dropdown(
                                id="disruption-airline-filter",
                                placeholder="Select airline(s)",
                                multi=True,
                                clearable=True,
                                className="dashboard-dropdown"
                            )

                        ],

                        className="filter-item"
                    ),


                    # -----------------------------------------
                    # MONTH FILTER
                    # -----------------------------------------

                    html.Div(

                        [

                            html.Label(
                                "Month",
                                className="filter-label"
                            ),

                            dcc.RangeSlider(
                                id="disruption-month-filter",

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

                        ],

                        className="filter-item filter-month"
                    )

                ],

                className="filter-bar"
            ),


            # =================================================
            # CHART 16
            # =================================================

            html.Div(

                [

                    html.H3(
                        "1. Delay Cause Ranking",
                        className="section-title"
                    ),

                    html.P(
                        "Total delay minutes contributed by each recorded delay cause.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="delay-cause-ranking"
                    )

                ],

                className="chart-card"
            ),


            # =================================================
            # CHART 17
            # =================================================

            html.Div(

                [

                    html.H3(
                        "2. Delay Cause Contribution",
                        className="section-title"
                    ),

                    html.P(
                        "Share of total recorded delay minutes attributable to each cause.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="delay-cause-contribution"
                    )

                ],

                className="chart-card"
            ),


            # =================================================
            # CHART 18
            # =================================================

            html.Div(

                [

                    html.H3(
                        "3. Cancellation Reason Breakdown",
                        className="section-title"
                    ),

                    html.P(
                        "Number of cancelled flights by recorded cancellation reason.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="cancellation-reason-breakdown"
                    )

                ],

                className="chart-card"
            ),


            # =================================================
            # CHART 19
            # =================================================

            html.Div(

                [

                    html.H3(
                        "4. Cancellation Rate by Airline",
                        className="section-title"
                    ),

                    html.P(
                        "Percentage of scheduled flights cancelled by each airline.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="cancellation-rate-airline"
                    )

                ],

                className="chart-card"
            ),


            # =================================================
            # CHART 20
            # =================================================

            html.Div(

                [

                    html.H3(
                        "5. Disruption Impact Analysis",
                        className="section-title"
                    ),

                    html.P(
                        "Comparison of delayed, cancelled and diverted flights.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="disruption-impact"
                    )

                ],

                className="chart-card"
            )

        ],

        className="dashboard-container"
    )


# =========================================================
# CALLBACKS
# =========================================================

def register_callbacks(app):


    # =====================================================
    # AIRLINE OPTIONS
    # =====================================================

    @app.callback(

        Output(
            "disruption-airline-filter",
            "options"
        ),

        Input(
            "disruption-month-filter",
            "value"
        )

    )

    def update_airline_options(month_range):

        query = """

            SELECT DISTINCT
                airline_code

            FROM dashboard_disruptions

            WHERE month BETWEEN
                :month_start
                AND
                :month_end

            ORDER BY airline_code

        """

        params = {

            "month_start": month_range[0],
            "month_end": month_range[1]

        }

        df = load_data(
            query,
            params
        )

        options = [

            {
                "label": "All Airlines",
                "value": "ALL"
            }

        ]

        options.extend(

            [

                {
                    "label": code,
                    "value": code
                }

                for code in df["airline_code"]

            ]

        )

        return options


    # =====================================================
    # DEFAULT AIRLINE
    # =====================================================

    @app.callback(

        Output(
            "disruption-airline-filter",
            "value"
        ),

        Input(
            "disruption-airline-filter",
            "options"
        )

    )

    def set_default_airline(options):

        if options:

            return ["ALL"]

        return []


    # =====================================================
    # MAIN DASHBOARD CALLBACK
    # =====================================================

    @app.callback(

        [

            Output(
                "delay-cause-ranking",
                "figure"
            ),

            Output(
                "delay-cause-contribution",
                "figure"
            ),

            Output(
                "cancellation-reason-breakdown",
                "figure"
            ),

            Output(
                "cancellation-rate-airline",
                "figure"
            ),

            Output(
                "disruption-impact",
                "figure"
            )

        ],

        [

            Input(
                "disruption-airline-filter",
                "value"
            ),

            Input(
                "disruption-month-filter",
                "value"
            )

        ]

    )

    def update_dashboard(
        airline,
        month_range
    ):

        where_clause, params = build_filter(
            airline,
            month_range
        )


        # =================================================
        # BASE DATA
        # =================================================

        base_query = f"""

            SELECT

                airline_code,
                month,

                total_flights,
                operated_flights,
                cancelled_flights,
                diverted_flights,

                delayed_flights,
                departure_delayed_flights,

                sum_arrival_delay,
                sum_departure_delay,

                air_system_delay,
                security_delay,
                airline_delay,
                late_aircraft_delay,
                weather_delay,

                carrier_cancellations,
                weather_cancellations,
                air_system_cancellations,
                security_cancellations,
                unknown_cancellations

            FROM dashboard_disruptions

            {where_clause}

        """

        df = load_data(
            base_query,
            params
        )


        # =================================================
        # SAFETY FOR EMPTY FILTER RESULTS
        # =================================================

        if df.empty:

            empty_figure = px.scatter(
                title="No data available for the selected filters."
            )

            return (
                empty_figure,
                empty_figure,
                empty_figure,
                empty_figure,
                empty_figure
            )


        # =================================================
        # CHART 16
        # DELAY CAUSE RANKING
        # =================================================

        delay_query = f"""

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

            FROM dashboard_disruptions

            {where_clause}

        """

        delay_df = load_data(
            delay_query,
            params
        )

        delay_data = pd.DataFrame(

            {

                "Cause": [

                    "Air System",
                    "Security",
                    "Airline",
                    "Late Aircraft",
                    "Weather"

                ],

                "Delay Minutes": [

                    delay_df.iloc[0]["air_system_delay"],
                    delay_df.iloc[0]["security_delay"],
                    delay_df.iloc[0]["airline_delay"],
                    delay_df.iloc[0]["late_aircraft_delay"],
                    delay_df.iloc[0]["weather_delay"]

                ]

            }

        )

        delay_data = delay_data.sort_values(
            "Delay Minutes",
            ascending=True
        )

        fig1 = px.bar(

            delay_data,

            x="Delay Minutes",
            y="Cause",

            orientation="h",

            title="Delay Minutes by Cause",

            text="Delay Minutes"

        )

        fig1.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside"
        )


        # =================================================
        # CHART 17
        # DELAY CAUSE CONTRIBUTION
        # =================================================

        contribution_df = delay_data.copy()

        total_delay_minutes = (
            contribution_df["Delay Minutes"].sum()
        )

        if total_delay_minutes > 0:

            contribution_df["Contribution %"] = (

                contribution_df["Delay Minutes"]
                * 100
                / total_delay_minutes

            )

        else:

            contribution_df["Contribution %"] = 0


        fig2 = px.pie(

            contribution_df,

            names="Cause",

            values="Delay Minutes",

            hole=0.45,

            title="Share of Total Delay Minutes"

        )

        fig2.update_traces(

            texttemplate="%{percent:.1%}",

            hovertemplate=(
                "<b>%{label}</b><br>"
                "Delay Minutes: %{value:,.0f}<br>"
                "Share: %{percent:.1%}"
                "<extra></extra>"
            )

        )


        # =================================================
        # CHART 18
        # CANCELLATION REASON BREAKDOWN
        # =================================================

        cancellation_query = f"""

            SELECT

                SUM(carrier_cancellations)
                    AS carrier_cancellations,

                SUM(weather_cancellations)
                    AS weather_cancellations,

                SUM(air_system_cancellations)
                    AS air_system_cancellations,

                SUM(security_cancellations)
                    AS security_cancellations,

                SUM(unknown_cancellations)
                    AS unknown_cancellations

            FROM dashboard_disruptions

            {where_clause}

        """

        cancellation_df = load_data(

            cancellation_query,
            params

        )

        cancellation_data = pd.DataFrame(

            {

                "Reason": [

                    "Carrier",
                    "Weather",
                    "Air System",
                    "Security",
                    "Unknown"

                ],

                "Cancelled Flights": [

                    cancellation_df.iloc[0][
                        "carrier_cancellations"
                    ],

                    cancellation_df.iloc[0][
                        "weather_cancellations"
                    ],

                    cancellation_df.iloc[0][
                        "air_system_cancellations"
                    ],

                    cancellation_df.iloc[0][
                        "security_cancellations"
                    ],

                    cancellation_df.iloc[0][
                        "unknown_cancellations"
                    ]

                ]

            }

        )

        fig3 = px.pie(

            cancellation_data,

            names="Reason",

            values="Cancelled Flights",

            hole=0.45,

            title="Cancellation Reasons"

        )

        fig3.update_traces(

            texttemplate="%{percent:.1%}",

            hovertemplate=(
                "<b>%{label}</b><br>"
                "Cancelled Flights: %{value:,.0f}<br>"
                "Share: %{percent:.1%}"
                "<extra></extra>"
            )

        )


        # =================================================
        # CHART 19
        # CANCELLATION RATE BY AIRLINE
        # =================================================

        airline_query = f"""

            SELECT

                airline_code,

                SUM(total_flights)
                    AS total_flights,

                SUM(cancelled_flights)
                    AS cancelled_flights,

                SUM(cancelled_flights) * 100.0
                    / NULLIF(
                        SUM(total_flights),
                        0
                    )
                    AS cancellation_rate

            FROM dashboard_disruptions

            {where_clause}

            GROUP BY airline_code

            ORDER BY cancellation_rate DESC

        """

        airline_df = load_data(

            airline_query,

            params

        )

        fig4 = px.bar(

            airline_df,

            x="airline_code",

            y="cancellation_rate",

            title="Cancellation Rate by Airline",

            text="cancellation_rate",

            hover_data={

                "total_flights": ":,",
                "cancelled_flights": ":,",
                "cancellation_rate": ".2f"

            }

        )

        fig4.update_traces(

            texttemplate="%{text:.2f}%",

            textposition="outside"

        )


        # =================================================
        # CHART 20
        # DISRUPTION IMPACT ANALYSIS
        # =================================================

        impact_query = f"""

            SELECT

                SUM(total_flights)
                    AS total_flights,

                SUM(delayed_flights)
                    AS delayed_flights,

                SUM(cancelled_flights)
                    AS cancelled_flights,

                SUM(diverted_flights)
                    AS diverted_flights

            FROM dashboard_disruptions

            {where_clause}

        """

        impact_df = load_data(

            impact_query,

            params

        )

        impact_data = pd.DataFrame(

            {

                "Disruption Type": [

                    "Delayed Flights",
                    "Cancelled Flights",
                    "Diverted Flights"

                ],

                "Flights": [

                    impact_df.iloc[0][
                        "delayed_flights"
                    ],

                    impact_df.iloc[0][
                        "cancelled_flights"
                    ],

                    impact_df.iloc[0][
                        "diverted_flights"
                    ]

                ]

            }

        )

        fig5 = px.bar(

            impact_data,

            x="Disruption Type",

            y="Flights",

            title="Overall Disruption Impact",

            text="Flights"

        )

        fig5.update_traces(

            texttemplate="%{text:,.0f}",

            textposition="outside"

        )


        # =================================================
        # COMMON LAYOUT
        # =================================================

        for fig in [
            fig1,
            fig2,
            fig3,
            fig4,
            fig5
        ]:

            fig.update_layout(

                template="plotly_white",

                margin=dict(
                    l=50,
                    r=40,
                    t=70,
                    b=50
                ),

                hoverlabel=dict(
                    namelength=-1
                )

            )


        return (

            fig1,
            fig2,
            fig3,
            fig4,
            fig5

        )