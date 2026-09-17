import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from dash import html, dcc, Output
from sqlalchemy import text
from plotly.subplots import make_subplots

from database import engine


# =========================================================
# DATABASE HELPER
# =========================================================

def load_data(query, params=None):
    """
    Retrieves already-aggregated SQL results.

    All analytical calculations remain in MySQL.
    Python is used only for visualization and
    presentation-level transformations.
    """

    return pd.read_sql(
        text(query),
        engine,
        params=params or {}
    )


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
                        "Airport Performance",
                        className="page-title"
                    ),

                    html.P(
                        "Top 15 U.S. airports by operated flight volume, "
                        "with reliability, delays, and performance trends.",
                        className="page-subtitle"
                    )
                ]
            ),


            # =================================================
            # CHART 1
            # U.S. AIRPORT PERFORMANCE MAP
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Top 15 U.S. Airport Performance",
                        className="section-title"
                    ),

                    html.P(
                        "Bubble size represents total flight volume. "
                        "Bubble color represents departure delay rate.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="airport-performance-map",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),


            # =================================================
            # CHART 2
            # AIRPORT PERFORMANCE MATRIX
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airport Performance Matrix",
                        className="section-title"
                    ),

                    html.P(
                        "Percentage metrics and average delay durations "
                        "are shown separately to keep their scales meaningful.",
                        className="chart-description"
                    ),

                    dcc.Graph(
                        id="airport-performance-matrix",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),


            # =================================================
            # CHART 3
            # AIRPORT RELIABILITY RANKING
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airport Reliability Ranking",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airport-reliability-ranking",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),


            # =================================================
            # CHART 4
            # VOLUME VS RELIABILITY
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airport Volume vs Reliability",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airport-volume-reliability",
                        config={
                            "displayModeBar": False
                        }
                    )
                ]
            ),


            # =================================================
            # CHART 5
            # AIRPORT PERFORMANCE OVER TIME
            # =================================================

            html.Div(

                className="chart-card",

                children=[

                    html.H3(
                        "Airport Performance Over Time",
                        className="section-title"
                    ),

                    dcc.Graph(
                        id="airport-performance-time",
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
    # MAIN CALLBACK
    # =====================================================

    @app.callback(

        [

            Output(
                "airport-performance-map",
                "figure"
            ),

            Output(
                "airport-performance-matrix",
                "figure"
            ),

            Output(
                "airport-reliability-ranking",
                "figure"
            ),

            Output(
                "airport-volume-reliability",
                "figure"
            ),

            Output(
                "airport-performance-time",
                "figure"
            )
        ],

        []
    )

    def update_dashboard():

        # =================================================
        # AIRPORT DETAILS
        #
        # Source:
        # airports reference table
        #
        # Used for:
        # - airport name
        # - city
        # - state
        # - latitude
        # - longitude
        #
        # These are descriptive/location fields,
        # not analytical calculations.
        # =================================================

        airport_details_query = """

            SELECT

                IATA_CODE AS airport_code,

                AIRPORT AS airport_name,

                CITY AS city,

                STATE AS state,

                LATITUDE AS latitude,

                LONGITUDE AS longitude

            FROM airports

        """

        airport_details_df = load_data(

            airport_details_query

        )


        # =================================================
        # CHART 1
        # U.S. AIRPORT PERFORMANCE MAP
        #
        # Top 15 definition:
        #
        # Airports with the highest total number
        # of operated flights across the dataset.
        #
        # This is a project-specific presentation
        # choice used to keep the dashboard readable.
        # =================================================

        airport_query = """

            WITH top_airports AS (

                SELECT

                    airport_code

                FROM dashboard_airports

                GROUP BY

                    airport_code

                ORDER BY

                    SUM(operated_flights) DESC

                LIMIT 15
            )

            SELECT

                d.airport_code,

                SUM(d.total_flights)
                    AS total_flights,

                SUM(d.operated_flights)
                    AS operated_flights,

                SUM(d.cancelled_flights)
                    AS cancelled_flights,

                SUM(d.on_time_departures)
                    AS on_time_departures,

                SUM(d.delayed_departures)
                    AS delayed_departures,

                SUM(d.diverted_flights)
                    AS diverted_flights,

                SUM(d.sum_arrival_delay)
                    AS total_arrival_delay,

                SUM(d.sum_departure_delay)
                    AS total_departure_delay,


                -- Departure delay rate

                SUM(d.delayed_departures) * 100.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS departure_delay_rate,


                -- Departure on-time rate

                (
                    SUM(d.operated_flights)
                    -
                    SUM(d.delayed_departures)
                ) * 100.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS departure_on_time_rate,


                -- Cancellation rate

                SUM(d.cancelled_flights) * 100.0
                    /
                    NULLIF(
                        SUM(d.total_flights),
                        0
                    )
                    AS cancellation_rate,


                -- Average arrival delay

                SUM(d.sum_arrival_delay) * 1.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS avg_arrival_delay,


                -- Average departure delay

                SUM(d.sum_departure_delay) * 1.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS avg_departure_delay


            FROM dashboard_airports d


            INNER JOIN top_airports t

                ON d.airport_code = t.airport_code


            GROUP BY

                d.airport_code

        """

        airport_df = load_data(

            airport_query

        )


        # -------------------------------------------------
        # MERGE PERFORMANCE + LOCATION
        #
        # SQL provides performance metrics.
        # airports table provides geographic information.
        #
        # airport_code is the common key.
        #
        # This is a presentation-level merge only.
        # -------------------------------------------------

        airport_df = airport_df.merge(

            airport_details_df,

            on="airport_code",

            how="left"

        )


        # -------------------------------------------------
        # REMOVE AIRPORTS WITH MISSING COORDINATES
        #
        # Presentation-only step.
        #
        # Airports without latitude/longitude cannot
        # be plotted on the geographic map.
        # -------------------------------------------------

        map_df = airport_df[

            airport_df["latitude"].notna()

            &

            airport_df["longitude"].notna()

        ].copy()


        # -------------------------------------------------
        # CREATE MAP
        #
        # Bubble size:
        # Total Flights
        #
        # Bubble color:
        # Departure Delay Rate
        # -------------------------------------------------

        map_fig = px.scatter_geo(

            map_df,

            lat="latitude",

            lon="longitude",

            size="total_flights",

            color="departure_delay_rate",

            hover_name="airport_name",

            hover_data={

                "airport_code": True,

                "city": True,

                "state": True,

                "total_flights": ":,",

                "operated_flights": ":,",

                "departure_delay_rate": ":.2f",

                "departure_on_time_rate": ":.2f",

                "cancellation_rate": ":.2f",

                "avg_arrival_delay": ":.2f",

                "avg_departure_delay": ":.2f",

                "latitude": False,

                "longitude": False

            },

            scope="usa",

            projection="albers usa",

            labels={

                "departure_delay_rate":
                    "Departure Delay Rate (%)",

                "total_flights":
                    "Total Flights"

            }

        )


        map_fig.update_layout(

            geo=dict(

                scope="usa",

                projection_type="albers usa",

                showland=True,

                showcountries=True,

                showsubunits=True

            ),

            coloraxis_colorbar=dict(

                title="Departure<br>Delay Rate (%)",

                ticksuffix="%"

            ),

            margin=dict(

                l=10,

                r=10,

                t=10,

                b=10

            )

        )


        # =================================================
        # CHART 2
        # AIRPORT PERFORMANCE MATRIX
        #
        # IMPORTANT:
        #
        # Percentage metrics and delay-duration metrics
        # use different units.
        #
        # Therefore they receive separate heatmaps
        # and separate color legends.
        # =================================================

        matrix_df = airport_df[

            [

                "airport_code",

                "departure_delay_rate",

                "departure_on_time_rate",

                "cancellation_rate",

                "avg_arrival_delay",

                "avg_departure_delay"

            ]

        ].copy()


        # -------------------------------------------------
        # PERCENTAGE METRICS
        # -------------------------------------------------

        percentage_df = matrix_df[

            [

                "airport_code",

                "departure_delay_rate",

                "departure_on_time_rate",

                "cancellation_rate"

            ]

        ].set_index(

            "airport_code"

        )


        percentage_df.columns = [

            "Departure Delay (%)",

            "Departure On-Time (%)",

            "Cancellation (%)"

        ]


        # -------------------------------------------------
        # DELAY DURATION METRICS
        # -------------------------------------------------

        delay_df = matrix_df[

            [

                "airport_code",

                "avg_arrival_delay",

                "avg_departure_delay"

            ]

        ].set_index(

            "airport_code"

        )


        delay_df.columns = [

            "Avg Arrival Delay (min)",

            "Avg Departure Delay (min)"

        ]


        # -------------------------------------------------
        # CREATE TWO HEATMAPS IN ONE FIGURE
        #
        # Heatmap 1:
        # Percentage metrics
        #
        # Heatmap 2:
        # Delay duration metrics
        #
        # Separate colorbars prevent percentages
        # and minutes from sharing the same scale.
        # -------------------------------------------------

        matrix_fig = make_subplots(

            rows=1,

            cols=2,

            shared_yaxes=True,

            horizontal_spacing=0.08,

            subplot_titles=(

                "Percentage Metrics",

                "Average Delay Duration"

            )

        )


        # -------------------------------------------------
        # PERCENTAGE HEATMAP
        # -------------------------------------------------

        matrix_fig.add_trace(

            go.Heatmap(

                z=percentage_df.values,

                x=percentage_df.columns,

                y=percentage_df.index,

                coloraxis="coloraxis",

                hovertemplate=

                    "<b>%{y}</b><br>"

                    "%{x}: %{z:.2f}%"

                    "<extra></extra>"

            ),

            row=1,

            col=1

        )


        # -------------------------------------------------
        # DELAY DURATION HEATMAP
        # -------------------------------------------------

        matrix_fig.add_trace(

            go.Heatmap(

                z=delay_df.values,

                x=delay_df.columns,

                y=delay_df.index,

                coloraxis="coloraxis2",

                hovertemplate=

                    "<b>%{y}</b><br>"

                    "%{x}: %{z:.2f} min"

                    "<extra></extra>"

            ),

            row=1,

            col=2

        )


        # -------------------------------------------------
        # COLOR LEGEND 1
        #
        # Percentage metrics
        # -------------------------------------------------

        matrix_fig.update_layout(

            coloraxis=dict(

                colorbar=dict(

                    title="Percentage (%)",

                    x=0.46,

                    len=0.85

                )

            ),

            coloraxis2=dict(

                colorbar=dict(

                    title="Delay (min)",

                    x=1.02,

                    len=0.85

                )

            ),

            margin=dict(

                l=70,

                r=100,

                t=70,

                b=70

            ),

            height=520

        )


        matrix_fig.update_xaxes(

            tickangle=-25

        )


        matrix_fig.update_yaxes(

            title="Airport",

            autorange="reversed"

        )


        # =================================================
        # CHART 3
        # AIRPORT RELIABILITY RANKING
        # =================================================

        ranking_query = """

            WITH top_airports AS (

                SELECT

                    airport_code

                FROM dashboard_airports

                GROUP BY

                    airport_code

                ORDER BY

                    SUM(operated_flights) DESC

                LIMIT 15
            )


            SELECT

                d.airport_code,

                SUM(d.total_flights)
                    AS total_flights,

                SUM(d.operated_flights)
                    AS operated_flights,

                SUM(d.on_time_departures)
                    AS on_time_departures,

                SUM(d.delayed_departures)
                    AS delayed_departures,


                -- Departure on-time rate

                SUM(d.on_time_departures) * 100.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS departure_on_time_rate


            FROM dashboard_airports d


            INNER JOIN top_airports t

                ON d.airport_code = t.airport_code


            GROUP BY

                d.airport_code


            ORDER BY

                departure_on_time_rate DESC

        """


        ranking_df = load_data(

            ranking_query

        )


        # -------------------------------------------------
        # ADD AIRPORT DETAILS
        # -------------------------------------------------

        ranking_df = ranking_df.merge(

            airport_details_df[

                [

                    "airport_code",

                    "airport_name",

                    "city",

                    "state"

                ]

            ],

            on="airport_code",

            how="left"

        )


        # -------------------------------------------------
        # CREATE DISPLAY LABEL
        # -------------------------------------------------

        ranking_df["airport_label"] = (

            ranking_df["airport_code"]

            + " | "

            + ranking_df["city"]

            + ", "

            + ranking_df["state"]

        )


        # -------------------------------------------------
        # CREATE RANKING CHART
        # -------------------------------------------------

        ranking_fig = px.bar(

            ranking_df,

            x="departure_on_time_rate",

            y="airport_label",

            orientation="h",

            text="departure_on_time_rate",

            hover_data={

                "airport_code": True,

                "airport_name": True,

                "city": True,

                "state": True,

                "operated_flights": ":,",

                "departure_on_time_rate": ":.2f"

            },

            labels={

                "departure_on_time_rate":
                    "Departure On-Time Rate (%)",

                "airport_label":
                    "Airport"

            }

        )


        ranking_fig.update_traces(

            texttemplate="%{text:.2f}%",

            textposition="outside"

        )


        ranking_fig.update_layout(

            yaxis={

                "categoryorder":
                    "total ascending"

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
        # CHART 4
        # AIRPORT VOLUME VS RELIABILITY
        # =================================================

        scatter_query = """

            WITH top_airports AS (

                SELECT

                    airport_code

                FROM dashboard_airports

                GROUP BY

                    airport_code

                ORDER BY

                    SUM(operated_flights) DESC

                LIMIT 15
            )


            SELECT

                d.airport_code,

                SUM(d.total_flights)
                    AS total_flights,

                SUM(d.operated_flights)
                    AS operated_flights,

                SUM(d.on_time_departures)
                    AS on_time_departures,

                SUM(d.delayed_departures)
                    AS delayed_departures,

                SUM(d.cancelled_flights)
                    AS cancelled_flights,


                -- Departure on-time rate

                SUM(d.on_time_departures) * 100.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS departure_on_time_rate,


                -- Cancellation rate

                SUM(d.cancelled_flights) * 100.0
                    /
                    NULLIF(
                        SUM(d.total_flights),
                        0
                    )
                    AS cancellation_rate


            FROM dashboard_airports d


            INNER JOIN top_airports t

                ON d.airport_code = t.airport_code


            GROUP BY

                d.airport_code

        """


        scatter_df = load_data(

            scatter_query

        )


        # -------------------------------------------------
        # ADD AIRPORT DETAILS
        # -------------------------------------------------

        scatter_df = scatter_df.merge(

            airport_details_df,

            on="airport_code",

            how="left"

        )


        # -------------------------------------------------
        # DISPLAY LABEL
        # -------------------------------------------------

        scatter_df["airport_label"] = (

            scatter_df["airport_code"]

            + " | "

            + scatter_df["city"]

        )


        # -------------------------------------------------
        # CREATE SCATTER CHART
        # -------------------------------------------------

        scatter_fig = px.scatter(

            scatter_df,

            x="operated_flights",

            y="departure_on_time_rate",

            size="total_flights",

            color="cancellation_rate",

            hover_name="airport_label",

            hover_data={

                "airport_code": True,

                "airport_name": True,

                "city": True,

                "state": True,

                "operated_flights": ":,",

                "total_flights": ":,",

                "departure_on_time_rate": ":.2f",

                "cancellation_rate": ":.2f"

            },

            labels={

                "operated_flights":
                    "Operated Flights",

                "departure_on_time_rate":
                    "Departure On-Time Rate (%)",

                "cancellation_rate":
                    "Cancellation Rate (%)"

            }

        )


        scatter_fig.update_yaxes(

            ticksuffix="%"

        )


        scatter_fig.update_layout(

            coloraxis_colorbar=dict(

                title="Cancellation<br>Rate (%)",

                ticksuffix="%"

            ),

            margin=dict(

                l=20,

                r=40,

                t=30,

                b=20

            )

        )


        # =================================================
        # CHART 5
        # AIRPORT PERFORMANCE OVER TIME
        # =================================================

        monthly_query = """

            WITH top_airports AS (

                SELECT

                    airport_code

                FROM dashboard_airports

                GROUP BY

                    airport_code

                ORDER BY

                    SUM(operated_flights) DESC

                LIMIT 15
            )


            SELECT

                d.airport_code,

                d.month,

                SUM(d.operated_flights)
                    AS operated_flights,

                SUM(d.on_time_departures)
                    AS on_time_departures,

                SUM(d.delayed_departures)
                    AS delayed_departures,


                -- Departure on-time rate

                SUM(d.on_time_departures) * 100.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS departure_on_time_rate,


                -- Departure delay rate

                SUM(d.delayed_departures) * 100.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS departure_delay_rate,


                -- Average arrival delay

                SUM(d.sum_arrival_delay) * 1.0
                    /
                    NULLIF(
                        SUM(d.operated_flights),
                        0
                    )
                    AS avg_arrival_delay


            FROM dashboard_airports d


            INNER JOIN top_airports t

                ON d.airport_code = t.airport_code


            GROUP BY

                d.airport_code,

                d.month


            ORDER BY

                d.month

        """


        monthly_df = load_data(

            monthly_query

        )


        # -------------------------------------------------
        # ADD LOCATION DETAILS
        # -------------------------------------------------

        monthly_df = monthly_df.merge(

            airport_details_df[

                [

                    "airport_code",

                    "city",

                    "state"

                ]

            ],

            on="airport_code",

            how="left"

        )


        # -------------------------------------------------
        # MONTH NUMBER → MONTH NAME
        #
        # Presentation transformation only.
        #
        # Source:
        # Standard calendar month numbering.
        # -------------------------------------------------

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

            monthly_df["month"].map(

                month_names

            )

        )


        # -------------------------------------------------
        # DISPLAY LABEL
        # -------------------------------------------------

        monthly_df["airport_label"] = (

            monthly_df["airport_code"]

            + " | "

            + monthly_df["city"]

        )


        # -------------------------------------------------
        # CREATE TIME SERIES
        # -------------------------------------------------

        monthly_fig = px.line(

            monthly_df,

            x="month_name",

            y="departure_delay_rate",

            color="airport_label",

            markers=True,

            labels={

                "month_name":
                    "Month",

                "departure_delay_rate":
                    "Departure Delay Rate (%)",

                "airport_label":
                    "Airport"

            },

            hover_data={

                "airport_code": True,

                "city": True,

                "state": True,

                "operated_flights": ":,",

                "departure_delay_rate": ":.2f",

                "departure_on_time_rate": ":.2f",

                "avg_arrival_delay": ":.2f"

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
        # RETURN ALL FIVE FIGURES
        # =================================================

        return (

            map_fig,

            matrix_fig,

            ranking_fig,

            scatter_fig,

            monthly_fig

        )