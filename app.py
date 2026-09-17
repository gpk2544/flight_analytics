from dash import Dash, html, dcc, Input, Output

from dashboards import (
    dashboard_overview,
    dashboard_airlines,
    dashboard_airports,
    dashboard_disruptions,
    insight
)


# =========================================================
# APP INITIALIZATION
# =========================================================

app = Dash(
    __name__,
    suppress_callback_exceptions=True
)

app.title = "Flight Analytics Dashboard"


# =========================================================
# TOP NAVIGATION
# =========================================================

top_nav = html.Header(
    [

        # -------------------------------------------------
        # BRAND
        # -------------------------------------------------

        html.Div(
            [

                html.Div(
                    "✈",
                    className="brand-icon"
                ),

                html.Div(
                    [

                        html.Div(
                            "FLIGHT ANALYTICS",
                            className="brand-title"
                        ),

                        html.Div(
                            "2015 U.S. FLIGHT PERFORMANCE",
                            className="brand-subtitle"
                        )

                    ],
                    className="brand-text"
                )

            ],
            className="brand"
        ),


        # -------------------------------------------------
        # NAVIGATION
        # -------------------------------------------------

        html.Nav(
            [

                dcc.Link(
                    "Overview",
                    href="/",
                    className="nav-link"
                ),

                dcc.Link(
                    "Airlines",
                    href="/airlines",
                    className="nav-link"
                ),

                dcc.Link(
                    "Airports",
                    href="/airports",
                    className="nav-link"
                ),

                dcc.Link(
                    "Disruptions",
                    href="/disruptions",
                    className="nav-link"
                ),

                dcc.Link(
                    "Insights",
                    href="/insights",
                    className="nav-link"
                )

            ],
            className="top-nav-links"
        )

    ],
    className="top-navigation"
)


# =========================================================
# MAIN APPLICATION LAYOUT
# =========================================================

app.layout = html.Div(
    [

        # URL ROUTER
        dcc.Location(
            id="url",
            refresh=False
        ),

        # TOP NAVIGATION
        top_nav,

        # PAGE CONTENT
        html.Main(
            id="page-content",
            className="main-content"
        )

    ],
    className="app-shell"
)


# =========================================================
# PAGE NAVIGATION
# =========================================================

@app.callback(
    Output(
        "page-content",
        "children"
    ),

    Input(
        "url",
        "pathname"
    )
)
def render_page(pathname):

    if pathname == "/airlines":

        return dashboard_airlines.layout()

    elif pathname == "/airports":

        return dashboard_airports.layout()

    elif pathname == "/disruptions":

        return dashboard_disruptions.layout()

    elif pathname == "/insights":

        return insight.layout()

    return dashboard_overview.layout()


# =========================================================
# REGISTER DASHBOARD CALLBACKS
# =========================================================

dashboard_overview.register_callbacks(app)

dashboard_airlines.register_callbacks(app)

dashboard_airports.register_callbacks(app)

dashboard_disruptions.register_callbacks(app)


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    app.run(
        debug=False,
        port=8050
    )