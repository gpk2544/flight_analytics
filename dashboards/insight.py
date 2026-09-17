import pandas as pd
import plotly.express as px

from dash import html, dcc
from sqlalchemy import text

from database import engine


# =========================================================
# DATA LOADER
# =========================================================

def load_data(query):

    """
    SQL performs all analytical work.

    Python only:
    - retrieves SQL results
    - performs presentation-only formatting
    - creates Plotly charts
    - renders Dash components
    """

    return pd.read_sql(
        text(query),
        engine
    )


# =========================================================
# COMMON CHART STYLE
# =========================================================

def apply_chart_style(fig):

    fig.update_layout(

        template="plotly_white",

        font=dict(
            family="Arial",
            size=13
        ),

        title=None,

        paper_bgcolor="white",
        plot_bgcolor="white",

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            font=dict(
                size=12
            )
        ),

        margin=dict(
            l=65,
            r=40,
            t=55,
            b=60
        ),

        hoverlabel=dict(
            font_size=13
        ),

        xaxis=dict(
            showgrid=True,
            gridwidth=1,
            zeroline=False
        ),

        yaxis=dict(
            showgrid=True,
            gridwidth=1,
            zeroline=False
        ),

        transition=dict(
            duration=500,
            easing="cubic-in-out"
        )
    )

    return fig


# =========================================================
# CHART CARD
# =========================================================

def chart_card(
    number,
    category,
    title,
    description,
    figure
):

    return html.Div(

        [

            # -------------------------------------------------
            # HEADER
            # -------------------------------------------------

            html.Div(

                [

                    html.Div(

                        [

                            html.Span(
                                number,
                                className="insight-number"
                            ),

                            html.Span(
                                category,
                                className="insight-category"
                            )

                        ],

                        className="insight-meta"
                    ),

                    html.H3(
                        title,
                        className="insight-chart-title"
                    ),

                    html.P(
                        description,
                        className="insight-chart-description"
                    )

                ],

                className="insight-chart-header"
            ),

            # -------------------------------------------------
            # CHART
            # -------------------------------------------------

            dcc.Graph(

                figure=figure,

                config={
                    "displayModeBar": False,
                    "responsive": True
                },

                style={
                    "height": "420px",
                    "width": "100%"
                },

                className="insight-graph"
            )

        ],

        className="insight-chart-card"
    )


# =========================================================
# INSIGHT 1
# WHEN DO DELAYS HAPPEN?
# =========================================================

def insight_1():

    query = """

        SELECT
            departure_hour,
            total_flights,
            operated_flights,
            cancelled_flights,
            delayed_arrival_flights,
            delayed_departure_flights,
            arrival_delay_rate,
            departure_delay_rate,
            avg_arrival_delay,
            avg_departure_delay

        FROM INSIGHT_1

        ORDER BY departure_hour

    """

    df = load_data(query)

    # Presentation-only label
    df["hour_label"] = df["departure_hour"].apply(
        lambda x: f"{int(x):02d}:00"
    )

    fig = px.line(

        df,

        x="hour_label",

        y=[
            "arrival_delay_rate",
            "departure_delay_rate"
        ],

        markers=True,

        labels={
            "hour_label": "Scheduled Departure Hour",
            "value": "Delay Rate (%)",
            "variable": "Metric"
        }
    )

    fig.update_traces(

        line=dict(
            width=3,
            shape="spline",
            smoothing=1.0
        ),

        marker=dict(
            size=7
        ),

        hovertemplate=(
            "%{y:.2f}%"
            "<extra></extra>"
        )
    )

    fig.update_layout(

        hovermode="x unified",

        xaxis_title="Scheduled Departure Hour",

        yaxis_title="Delay Rate (%)",

        legend_title="",

        height=420
    )

    apply_chart_style(fig)

    return chart_card(

        "01",

        "WHEN",

        "When Do Delays Happen?",

        "Delay frequency by scheduled departure hour across the 2015 network.",

        fig
    )


# =========================================================
# INSIGHT 2
# WHICH MONTHS STAND OUT?
# =========================================================

def insight_2():

    query = """

        SELECT
            MONTH,
            total_flights,
            operated_flights,
            cancelled_flights,
            delayed_arrival_flights,
            delayed_departure_flights,
            arrival_delay_rate,
            departure_delay_rate,
            cancellation_rate,
            avg_arrival_delay,
            avg_departure_delay

        FROM INSIGHT_2

        ORDER BY MONTH

    """

    df = load_data(query)

    month_names = {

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

    }

    # Presentation-only label
    df["month_name"] = df["MONTH"].map(
        month_names
    )

    fig = px.line(

        df,

        x="month_name",

        y=[
            "arrival_delay_rate",
            "departure_delay_rate",
            "cancellation_rate"
        ],

        markers=True,

        labels={
            "month_name": "Month",
            "value": "Rate (%)",
            "variable": "Metric"
        }
    )

    fig.update_traces(

        line=dict(
            width=3,
            shape="spline",
            smoothing=1.0
        ),

        marker=dict(
            size=7
        ),

        hovertemplate=(
            "%{y:.2f}%"
            "<extra></extra>"
        )
    )

    fig.update_layout(

        hovermode="x unified",

        xaxis_title="Month",

        yaxis_title="Rate (%)",

        legend_title="",

        height=420
    )

    apply_chart_style(fig)

    return chart_card(

        "02",

        "MONTH",

        "Which Months Stand Out?",

        "Monthly arrival delay, departure delay and cancellation rates.",

        fig
    )


# =========================================================
# INSIGHT 3
# FREQUENCY VS SEVERITY BY AIRLINE
# =========================================================

def insight_3():

    query = """

        SELECT
            airline_code,
            total_flights,
            operated_flights,
            cancelled_flights,
            delayed_arrival_flights,
            delayed_departure_flights,
            arrival_delay_rate,
            departure_delay_rate,
            cancellation_rate,
            avg_arrival_delay,
            avg_departure_delay

        FROM INSIGHT_3

        ORDER BY arrival_delay_rate DESC

    """

    df = load_data(query)

    fig = px.scatter(

        df,

        x="arrival_delay_rate",

        y="avg_arrival_delay",

        size="total_flights",

        text="airline_code",

        hover_name="airline_code",

        labels={
            "arrival_delay_rate": "Arrival Delay Rate (%)",
            "avg_arrival_delay": "Average Arrival Delay (min)",
            "total_flights": "Total Flights"
        }
    )

    fig.update_traces(

        textposition="top center",

        textfont=dict(
            size=12
        ),

        marker=dict(
            opacity=0.78,

            line=dict(
                width=1
            )
        ),

        hovertemplate=(

            "<b>%{hovertext}</b><br>"
            "Arrival Delay Rate: %{x:.2f}%<br>"
            "Average Arrival Delay: %{y:.2f} min"

            "<extra></extra>"
        )
    )

    fig.update_layout(

        xaxis_title="Arrival Delay Rate (%)",

        yaxis_title="Average Arrival Delay (min)",

        height=420,

        showlegend=False
    )

    apply_chart_style(fig)

    return chart_card(

        "03",

        "WHO",

        "Frequency vs Severity by Airline",

        "Delay frequency compared with average arrival-delay severity. Bubble size represents flight volume.",

        fig
    )


# =========================================================
# INSIGHT 4
# AIRPORT VOLUME VS RELIABILITY
# =========================================================

def insight_4():

    query = """

        SELECT
            volume_group,
            COUNT(*) AS airports,
            ROUND(AVG(total_flights), 0) AS avg_flights,
            ROUND(AVG(departure_delay_rate), 2) AS avg_departure_delay_rate,
            ROUND(AVG(cancellation_rate), 2) AS avg_cancellation_rate,
            ROUND(AVG(avg_departure_delay), 2) AS avg_departure_delay,
            ROUND(AVG(avg_arrival_delay), 2) AS avg_arrival_delay

        FROM
        (

            SELECT
                airport_code,
                total_flights,
                departure_delay_rate,
                cancellation_rate,
                avg_departure_delay,
                avg_arrival_delay,

                NTILE(4) OVER (
                    ORDER BY total_flights
                ) AS volume_group

            FROM INSIGHT_4

            WHERE operated_flights >= 1000

        ) AS airport_groups

        GROUP BY volume_group

        ORDER BY volume_group

    """

    df = load_data(query)

    df["volume_label"] = df["volume_group"].map(

        {
            1: "Q1 • Lowest",
            2: "Q2",
            3: "Q3",
            4: "Q4 • Highest"
        }

    )

    fig = px.line(

        df,

        x="volume_label",

        y="avg_departure_delay_rate",

        markers=True,

        text="avg_departure_delay_rate",

        labels={
            "volume_label": "Airport Volume Group",
            "avg_departure_delay_rate":
                "Average Departure Delay Rate (%)"
        }
    )

    fig.update_traces(

        line=dict(
            width=4,
            shape="spline",
            smoothing=1.0
        ),

        marker=dict(
            size=11
        ),

        textposition="top center",

        texttemplate="%{text:.2f}%",

        hovertemplate=(

            "<b>%{x}</b><br>"
            "Airports: %{customdata[0]}<br>"
            "Average Flights: %{customdata[1]:,.0f}<br>"
            "Departure Delay Rate: %{y:.2f}%"

            "<extra></extra>"
        ),

        customdata=df[
            [
                "airports",
                "avg_flights"
            ]
        ]
    )

    fig.update_layout(

        xaxis_title="Airport Volume Group",

        yaxis_title="Average Departure Delay Rate (%)",

        height=420,

        showlegend=False
    )

    apply_chart_style(fig)

    return chart_card(

        "04",

        "WHERE",

        "Airport Volume vs Reliability",

        "Departure-delay rate across airport volume quartiles.",

        fig
    )


# =========================================================
# INSIGHT 5
# WHAT CAUSES THE MOST DELAY?
# =========================================================

def insight_5():

    query = """

        SELECT
            delay_cause,
            delay_minutes,

            ROUND(
                delay_minutes * 100.0
                / NULLIF(
                    SUM(delay_minutes) OVER (),
                    0
                ),
                2
            ) AS contribution_pct

        FROM INSIGHT_5_CAUSES

        ORDER BY delay_minutes DESC

    """

    df = load_data(query)

    fig = px.bar(

        df,

        x="delay_minutes",

        y="delay_cause",

        orientation="h",

        text="contribution_pct",

        labels={
            "delay_minutes": "Attributed Delay Minutes",
            "delay_cause": "Delay Cause"
        }
    )

    fig.update_traces(

        texttemplate="%{text:.2f}%",

        textposition="outside",

        hovertemplate=(

            "<b>%{y}</b><br>"
            "Delay Minutes: %{x:,.0f}<br>"
            "Contribution: %{text:.2f}%"

            "<extra></extra>"
        )
    )

    fig.update_layout(

        yaxis=dict(
            categoryorder="total ascending"
        ),

        xaxis_title="Attributed Delay Minutes",

        yaxis_title="",

        height=420
    )

    apply_chart_style(fig)

    return chart_card(

        "05",

        "WHY",

        "What Causes the Most Delay?",

        "Contribution of the five recorded delay-cause categories to attributed delay minutes.",

        fig
    )


# =========================================================
# INSIGHT 6
# WHY ARE FLIGHTS CANCELLED?
# =========================================================

def insight_6():

    query = """

        SELECT
            cancellation_reason,
            cancelled_flights,

            ROUND(
                cancelled_flights * 100.0
                / NULLIF(
                    SUM(cancelled_flights) OVER (),
                    0
                ),
                2
            ) AS contribution_pct

        FROM INSIGHT_6_CAUSES

        ORDER BY cancelled_flights DESC

    """

    df = load_data(query)

    fig = px.bar(

        df,

        x="cancelled_flights",

        y="cancellation_reason",

        orientation="h",

        text="contribution_pct",

        labels={
            "cancelled_flights": "Cancelled Flights",
            "cancellation_reason": "Cancellation Reason"
        }
    )

    fig.update_traces(

        texttemplate="%{text:.2f}%",

        textposition="outside",

        hovertemplate=(

            "<b>%{y}</b><br>"
            "Cancelled Flights: %{x:,}<br>"
            "Contribution: %{text:.2f}%"

            "<extra></extra>"
        )
    )

    fig.update_layout(

        yaxis=dict(
            categoryorder="total ascending"
        ),

        xaxis_title="Cancelled Flights",

        yaxis_title="",

        height=420
    )

    apply_chart_style(fig)

    return chart_card(

        "06",

        "WHY",

        "Why Are Flights Cancelled?",

        "Recorded cancellation reasons and their contribution to categorized cancellations.",

        fig
    )


# =========================================================
# INSIGHT 7
# DOES DAY OF WEEK AFFECT RELIABILITY?
# =========================================================

def insight_7():

    query = """

        SELECT
            day_of_week,
            total_flights,
            operated_flights,
            cancelled_flights,
            delayed_arrival_flights,
            delayed_departure_flights,
            arrival_delay_rate,
            departure_delay_rate,
            cancellation_rate,
            avg_arrival_delay,
            avg_departure_delay

        FROM INSIGHT_7

        ORDER BY day_of_week

    """

    df = load_data(query)

    day_names = {

        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"

    }

    df["day_name"] = df["day_of_week"].map(
        day_names
    )

    fig = px.line(

        df,

        x="day_name",

        y=[
            "arrival_delay_rate",
            "departure_delay_rate",
            "cancellation_rate"
        ],

        markers=True,

        labels={
            "day_name": "Day",
            "value": "Rate (%)",
            "variable": "Metric"
        }
    )

    fig.update_traces(

        line=dict(
            width=3,
            shape="spline",
            smoothing=1.0
        ),

        marker=dict(
            size=7
        ),

        hovertemplate=(
            "%{y:.2f}%"
            "<extra></extra>"
        )
    )

    fig.update_layout(

        hovermode="x unified",

        xaxis_title="Day of Week",

        yaxis_title="Rate (%)",

        legend_title="",

        height=420
    )

    apply_chart_style(fig)

    return chart_card(

        "07",

        "WHEN",

        "Does the Day of the Week Affect Reliability?",

        "Arrival delays, departure delays and cancellations across the seven days.",

        fig
    )


# =========================================================
# INSIGHT 8
# WEATHER DISRUPTIONS BY MONTH
# =========================================================

def insight_8():

    query = """

        SELECT
            month,
            weather_delay_minutes,
            weather_cancellations,
            total_flights,
            weather_cancellation_rate

        FROM INSIGHT_8

        ORDER BY month

    """

    df = load_data(query)

    month_names = {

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

    }

    df["month_name"] = df["month"].map(
        month_names
    )

    fig = px.line(

        df,

        x="month_name",

        y="weather_cancellation_rate",

        markers=True,

        text="weather_cancellation_rate",

        labels={
            "month_name": "Month",
            "weather_cancellation_rate":
                "Weather Cancellation Rate (%)"
        }
    )

    fig.update_traces(

        line=dict(
            width=4,
            shape="spline",
            smoothing=1.0
        ),

        marker=dict(
            size=8
        ),

        textposition="top center",

        texttemplate="%{text:.2f}%",

        hovertemplate=(

            "<b>%{x}</b><br>"
            "Weather Cancellations: %{customdata[0]:,}<br>"
            "Weather Delay Minutes: %{customdata[1]:,.0f}<br>"
            "Weather Cancellation Rate: %{y:.2f}%"

            "<extra></extra>"
        ),

        customdata=df[
            [
                "weather_cancellations",
                "weather_delay_minutes"
            ]
        ]
    )

    fig.update_layout(

        xaxis_title="Month",

        yaxis_title="Weather Cancellation Rate (%)",

        height=420,

        showlegend=False
    )

    apply_chart_style(fig)

    return chart_card(

        "08",

        "WEATHER",

        "Are Weather Disruptions Concentrated in Particular Months?",

        "Monthly weather-related cancellation rates across the 2015 network.",

        fig
    )


# =========================================================
# INSIGHT 9
# DELAY RECOVERY
# =========================================================

def insight_9():

    query = """

        SELECT
            airline_code,
            delayed_departure_flights,
            recovered_flights,
            recovery_rate,
            avg_departure_delay,
            avg_arrival_delay,
            avg_minutes_recovered

        FROM INSIGHT_9

        ORDER BY recovery_rate DESC

    """

    df = load_data(query)

    fig = px.scatter(

        df,

        x="recovery_rate",

        y="avg_minutes_recovered",

        size="delayed_departure_flights",

        text="airline_code",

        hover_name="airline_code",

        labels={
            "recovery_rate": "Recovery Rate (%)",
            "avg_minutes_recovered":
                "Average Minutes Recovered",
            "delayed_departure_flights":
                "Delayed Departures"
        }
    )

    fig.update_traces(

        textposition="top center",

        textfont=dict(
            size=12
        ),

        marker=dict(
            opacity=0.78,

            line=dict(
                width=1
            )
        ),

        hovertemplate=(

            "<b>%{hovertext}</b><br>"
            "Recovery Rate: %{x:.2f}%<br>"
            "Average Minutes Recovered: %{y:.2f}"

            "<extra></extra>"
        )
    )

    fig.update_layout(

        xaxis_title="Recovery Rate (%)",

        yaxis_title="Average Minutes Recovered",

        height=420,

        showlegend=False
    )

    apply_chart_style(fig)

    return chart_card(

        "09",

        "RECOVERY",

        "How Much Do Flights Recover From Departure Delay?",

        "Recovery rate versus average minutes recovered among flights departing more than 15 minutes late.",

        fig
    )


# =========================================================
# INSIGHT 10
# ROUTE DISRUPTION
# =========================================================

def insight_10():

    query = """

        SELECT
            origin_airport,
            destination_airport,
            total_flights,
            operated_flights,
            cancelled_flights,
            delayed_arrival_flights,
            delayed_departure_flights,
            arrival_delay_rate,
            departure_delay_rate,
            cancellation_rate,
            avg_arrival_delay,
            avg_departure_delay

        FROM INSIGHT_10

        ORDER BY total_flights DESC

    """

    df = load_data(query)

    # Presentation-only route label
    df["route"] = (
        df["origin_airport"]
        + " → "
        + df["destination_airport"]
    )

    # Presentation-only display limit.
    # Analytical table remains untouched.
    display_df = df.head(15).copy()

    fig = px.bar(

        display_df,

        x="total_flights",

        y="route",

        orientation="h",

        text="arrival_delay_rate",

        labels={
            "total_flights": "Total Flights",
            "route": "Route",
            "arrival_delay_rate":
                "Arrival Delay Rate (%)"
        }
    )

    fig.update_traces(

        texttemplate="%{text:.2f}%",

        textposition="outside",

        hovertemplate=(

            "<b>%{y}</b><br>"
            "Total Flights: %{x:,}<br>"
            "Arrival Delay Rate: %{text:.2f}%"

            "<extra></extra>"
        )
    )

    fig.update_layout(

        yaxis=dict(
            categoryorder="total ascending"
        ),

        xaxis_title="Total Flights",

        yaxis_title="Route",

        height=420
    )

    apply_chart_style(fig)

    return chart_card(

        "10",

        "WHERE",

        "Which Routes Experience the Most Disruption?",

        "The 15 highest-volume routes are shown with their arrival-delay rates.",

        fig
    )


# =========================================================
# METRIC DEFINITIONS
# =========================================================

def definitions_section():

    definitions = [

        (
            "OPERATED FLIGHT",
            "CANCELLED = 0",
            "Used as the denominator for delay-rate calculations."
        ),

        (
            "CANCELLED FLIGHT",
            "CANCELLED = 1",
            "Included in cancellation counts and cancellation-rate calculations."
        ),

        (
            "DELAYED ARRIVAL",
            "ARRIVAL_DELAY > 15",
            "Project-defined threshold based on a common U.S. airline punctuality convention."
        ),

        (
            "DELAYED DEPARTURE",
            "DEPARTURE_DELAY > 15",
            "Same 15-minute project threshold applied to departure delay."
        ),

        (
            "DELAY RATE",
            "Delayed operated flights ÷ operated flights",
            "Cancelled flights are excluded from the denominator."
        ),

        (
            "CANCELLATION RATE",
            "Cancelled flights ÷ total scheduled flights",
            "All scheduled flights form the denominator."
        ),

        (
            "RECOVERED FLIGHT",
            "ARRIVAL_DELAY < DEPARTURE_DELAY",
            "Some departure delay was reduced before arrival."
        ),

        (
            "ROUTE",
            "ORIGIN → DESTINATION",
            "Project-specific route definition used for route-level analysis."
        ),

        (
            "AIRPORT VOLUME GROUP",
            "NTILE(4)",
            "Project-specific quartile grouping by total flight volume."
        ),

        (
            "MINIMUM AIRPORT SAMPLE",
            "1,000 operated flights",
            "Project-specific threshold used to reduce small-sample distortion."
        )

    ]

    return html.Div(

        [

            html.Div(
                "METRIC DEFINITIONS",
                className="definitions-kicker"
            ),

            html.H2(
                "How The Analysis Defines Each Metric",
                className="definitions-title"
            ),

            html.P(
                "The dashboard follows the same definitions used by the SQL investigation layer.",
                className="definitions-subtitle"
            ),

            html.Div(

                [

                    html.Div(

                        [

                            html.Div(
                                name,
                                className="definition-name"
                            ),

                            html.Div(
                                rule,
                                className="definition-rule"
                            ),

                            html.Div(
                                explanation,
                                className="definition-explanation"
                            )

                        ],

                        className="definition-card"
                    )

                    for name, rule, explanation in definitions

                ],

                className="definitions-grid"
            )

        ],

        className="definitions-panel"
    )


# =========================================================
# EXECUTIVE SUMMARY
# =========================================================

def final_takeaways():

    takeaways = [

        (
            "01",
            "TIMING",
            "Delays build through the day",
            [
                ("PEAK", "Around 20:00"),
                ("ARRIVAL", "25.47%"),
                ("DEPARTURE", "26.95%"),
                ("READ", "Later-day disruption is higher")
            ]
        ),

        (
            "02",
            "MONTH",
            "2015 disruption was uneven",
            [
                ("DELAY PEAK", "June"),
                ("ARRIVAL", "22.64%"),
                ("CANCEL PEAK", "February"),
                ("CANCEL RATE", "4.78%")
            ]
        ),

        (
            "03",
            "AIRLINES",
            "Frequency and severity are different",
            [
                ("FREQUENCY", "Delay rate"),
                ("SEVERITY", "Average minutes"),
                ("RECOVERY", "Separate dimension"),
                ("READ", "One metric is not enough")
            ]
        ),

        (
            "04",
            "AIRPORTS",
            "Volume groups show different delay patterns",
            [
                ("LOW VOLUME", "12.48%"),
                ("HIGH VOLUME", "17.12%"),
                ("CANCEL", "No rising pattern"),
                ("READ", "Association only")
            ]
        ),

        (
            "05",
            "CAUSES",
            "Delay minutes are concentrated",
            [
                ("LATE AIRCRAFT", "39.84%"),
                ("AIRLINE", "32.20%"),
                ("TOP TWO", "72.04%"),
                ("UNIT", "Delay minutes")
            ]
        ),

        (
            "06",
            "CANCELLATIONS",
            "Weather dominates categorized cancellations",
            [
                ("WEATHER", "54.35%"),
                ("AIRLINE", "28.11%"),
                ("AIR SYSTEM", "17.52%"),
                ("SECURITY", "0.02%")
            ]
        ),

        (
            "07",
            "WEEKDAY",
            "No simple weekday pattern",
            [
                ("HIGH ARRIVAL", "Thursday"),
                ("LOW ARRIVAL", "Saturday"),
                ("HIGH CANCEL", "Monday"),
                ("LOW CANCEL", "Friday")
            ]
        ),

        (
            "08",
            "WEATHER",
            "Weather disruption varies by month",
            [
                ("FEB CANCEL", "15,447"),
                ("FEB RATE", "3.60%"),
                ("JUNE DELAY", "380,699 min"),
                ("SEP RATE", "0.11%")
            ]
        ),

        (
            "09",
            "RECOVERY",
            "Delay recovery varies by airline",
            [
                ("UA", "78.59%"),
                ("DL", "74.25%"),
                ("WN", "74.38%"),
                ("HA", "33.29%")
            ]
        ),

        (
            "10",
            "ROUTES",
            "Route-level disruption is highly variable",
            [
                ("ATL → LGA", "22.94% arrival"),
                ("ATL → CLT", "14.13% arrival"),
                ("CLE → LGA", "8.24% cancellation"),
                ("READ", "Volume alone is insufficient")
            ]
        )

    ]

    return html.Div(

        [

            html.Div(
                "EXECUTIVE SUMMARY",
                className="takeaways-kicker"
            ),

            html.H2(
                "Ten Findings. One Operational Story.",
                className="takeaways-title"
            ),

            html.P(
                "The complete analytical picture from the 2015 U.S. flight network.",
                className="takeaways-subtitle"
            ),

            html.Div(

                [

                    html.Div(

                        [

                            html.Div(
                                number,
                                className="takeaway-number"
                            ),

                            html.Div(
                                category,
                                className="takeaway-category"
                            ),

                            html.H3(
                                heading,
                                className="takeaway-heading"
                            ),

                            html.Div(

                                [

                                    html.Div(

                                        [

                                            html.Div(
                                                label,
                                                className="takeaway-label"
                                            ),

                                            html.Div(
                                                value,
                                                className="takeaway-value"
                                            )

                                        ],

                                        className="takeaway-detail"
                                    )

                                    for label, value in details

                                ],

                                className="takeaway-details"
                            )

                        ],

                        className="takeaway-card"
                    )

                    for number, category, heading, details in takeaways

                ],

                className="takeaways-grid"
            )

        ],

        className="takeaways-panel"
    )


# =========================================================
# PAGE HERO
# =========================================================

def page_hero():

    return html.Div(

        [

            html.Div(

                [

                    html.Div(
                        "SQL ANALYTICAL INVESTIGATIONS",
                        className="page-kicker"
                    ),

                    html.H1(
                        "Analytical Insights",
                        className="page-title"
                    ),

                    html.P(
                        "Ten investigations explaining when, who, where and why flight disruptions occurred across the 2015 U.S. flight network.",
                        className="page-subtitle"
                    ),

                    html.Div(

                        [

                            html.Div(

                                [

                                    html.Div(
                                        "10",
                                        className="hero-stat-value"
                                    ),

                                    html.Div(
                                        "INVESTIGATIONS",
                                        className="hero-stat-label"
                                    )

                                ],

                                className="hero-stat"
                            ),

                            html.Div(

                                [

                                    html.Div(
                                        "5.8M",
                                        className="hero-stat-value"
                                    ),

                                    html.Div(
                                        "FLIGHTS",
                                        className="hero-stat-label"
                                    )

                                ],

                                className="hero-stat"
                            ),

                            html.Div(

                                [

                                    html.Div(
                                        "14",
                                        className="hero-stat-value"
                                    ),

                                    html.Div(
                                        "AIRLINES",
                                        className="hero-stat-label"
                                    )

                                ],

                                className="hero-stat"
                            ),

                            html.Div(

                                [

                                    html.Div(
                                        "2015",
                                        className="hero-stat-value"
                                    ),

                                    html.Div(
                                        "DATA YEAR",
                                        className="hero-stat-label"
                                    )

                                ],

                                className="hero-stat"
                            )

                        ],

                        className="hero-stats"
                    )

                ],

                className="page-header-content"
            )

        ],

        className="page-header"
    )


# =========================================================
# FINAL PAGE LAYOUT
# =========================================================

def layout():

    return html.Div(

        [

            # =================================================
            # HERO
            # =================================================

            page_hero(),


            # =================================================
            # 10 INVESTIGATION CHARTS
            # =================================================

            html.Div(

                [

                    insight_1(),
                    insight_2(),

                    insight_3(),
                    insight_4(),

                    insight_5(),
                    insight_6(),

                    insight_7(),
                    insight_8(),

                    insight_9(),
                    insight_10()

                ],

                className="insight-chart-grid"
            ),


            # =================================================
            # BOX 1
            # METRIC DEFINITIONS
            # =================================================

            definitions_section(),


            # =================================================
            # BOX 2
            # EXECUTIVE SUMMARY
            # =================================================

            final_takeaways()

        ],

        className="dashboard-page"
    )