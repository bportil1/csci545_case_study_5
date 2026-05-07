# ============================================================
# HCI Principles Demonstration App
# ------------------------------------------------------------
# Demonstrates:
# 1. Uncanny Valley
# 2. Typography
# 3. Performance vs Preference
# 4. Visibility and Feedback
# 5. Nudging
#
# Run:
# pip install dash plotly
# python app.py
#
# Open:
# http://127.0.0.1:8050
# ============================================================

from dash import Dash, html, dcc
import plotly.graph_objects as go

# ============================================================
# APP SETUP
# ============================================================

app = Dash(__name__)
app.title = "HCI Principles Demo"

# ============================================================
# TAB CONTENTS
# ============================================================

uncanny_tab = html.Div([

    html.H2("Uncanny Valley"),

    html.P(
        "This demonstration compares logical baseline machine-like responses "
        "with how a machine may attempt to speak more casually."
    ),

    # --------------------------------------------------------
    # CHAT DEMO SECTION
    # --------------------------------------------------------

    html.Div([

        # ROBOTIC RESPONSE
        html.Div([

            html.H3("Logical Machine-Like"),

            html.Div([
                html.P(
                    "USER: What is the weather today?",
                    style={"fontWeight": "bold"}
                ),

                html.Div(
                    "AI: Weather request processed.",
                    style={
                        "backgroundColor": "#222",
                        "padding": "12px",
                        "borderRadius": "10px",
                        "marginTop": "10px"
                    }
                )
            ])

        ], className="card", style={"flex": "1"}),

        # ALMOST HUMAN RESPONSE
        html.Div([

            html.H3("Machine attempt at Casual Human-like talk"),

            html.Div([

                html.P(
                    "USER: What is the weather today?",
                    style={"fontWeight": "bold"}
                ),

                html.Div(
                    "AI: Hmm... give me just a second... "
                    "I'm thinking... okay... "
                    "I think it might be sunny today :)",
                    style={
                        "backgroundColor": "#222",
                        "padding": "12px",
                        "borderRadius": "10px",
                        "marginTop": "10px",
                        "border": "2px solid #FF5555"
                    }
                )
            ])

        ], className="card", style={"flex": "1"})

    ], style={
        "display": "flex",
        "gap": "20px",
        "marginTop": "20px"
    }),

    # --------------------------------------------------------
    # EXPLANATION
    # --------------------------------------------------------

    html.Div([

        html.H3("Discussion"),

        html.P(
            "The first response is strictly logical and "
            "only informs the user that is processing the "
            "request. As such, this response is not likely "
            "inspire an emotional response. The second on "
            "the other hand gives the impression that instead "
            "of a search for information, the system is "
            "making an inference. This mismatch can create "
            "discomfort known as the Uncanny Valley effect."
        )

    ], style={
        "marginTop": "30px",
        "padding": "20px",
        "backgroundColor": "#1F1F1F",
        "borderRadius": "12px"
    }),

], style={
    "padding": "20px"
})

# ------------------------------------------------------------

typography_tab = html.Div([
    html.H2("Typography"),
    html.P(
        "This tab demonstrates how typography affects "
        "readability and user experience."
    ),

    html.Div([
        html.Div([
            html.H4("Poor Typography"),
            html.P(
                "This text is difficult to read because "
                "of poor spacing and small font.",
                style={
                    "fontSize": "10px",
                    "letterSpacing": "-1px",
                    "lineHeight": "12px"
                }
            )
        ], className="card"),

        html.Div([
            html.H4("Good Typography"),
            html.P(
                "This text is easier to read because "
                "it uses proper spacing and sizing.",
                style={
                    "fontSize": "18px",
                    "lineHeight": "30px"
                }
            )
        ], className="card")
    ], style={
        "display": "flex",
        "gap": "20px"
    }),

    html.Div([

        html.H3("Discussion"),

        html.P(
            "Both examples of text with different character spacing "
            "and font sizes have similar amounts of information "
            "to convey and yet the first example, with condensed text "
            "is much more difficult to read. The second on the "
            "other hand is much more accessible for those "
            "without perfect vision."
        )

    ], style={
        "marginTop": "30px",
        "padding": "20px",
        "backgroundColor": "#1F1F1F",
        "borderRadius": "12px"
    }),

])

# ------------------------------------------------------------

performance_tab = html.Div([
    html.H2("Performance vs Preference"),

    html.P(
        "This tab compares a minimal interface with "
        "a visually attractive interface."
    ),

    html.Div([
        html.Div([
            html.H3("Fast Minimal UI"),
            html.Button("Begin Processing")
        ], className="card"),

        html.Div([
            html.H3("Aesthetically Pleasing UI"),
            html.Button(
                "Begin Processing",
                style={
                    "backgroundColor": "#00CC96",
                    "color": "black",
                    "padding": "12px",
                    "borderRadius": "12px",
                    "fontWeight": "bold"
                }
            )
        ], className="card"),
    ], style={
        "display": "flex",
        "gap": "20px"
    }),

    html.Div([

        html.H3("Discussion"),

        html.P(
            "Both examples of buttons implement the "
            "same underlying machinery but on a quick "
            "inspection new users will, on a first "
            "impression assume the aesthetically "
            "pleasing buttons are from a website that "
            "is more developed even if the second is "
            "functionally equivalent to the first."
        )

    ], style={
        "marginTop": "30px",
        "padding": "20px",
        "backgroundColor": "#1F1F1F",
        "borderRadius": "12px"
    }),

])

# ------------------------------------------------------------

feedback_tab = html.Div([
    html.H2("Visibility and Feedback"),

    html.P(
        "This tab demonstrates the importance of "
        "system status visibility and user feedback."
    ),

    html.Div([
        html.Button(
            "Submit",
            style={
                "marginRight": "20px",
                "padding": "10px"
            }
        ),

        html.Div(
            "Status: Ready",
            style={
                "padding": "10px",
                "backgroundColor": "#222",
                "borderRadius": "8px",
                "display": "inline-block"
            }
        )
    ]),

    html.Div([

        html.H3("Discussion"),

        html.P(
            "Both buttons perform the same underlying "
            "procedures but the first has no interaction "
            "mechanism and as such the user has no way of "
            "knowing if the request was accepted. The second "
            "button on the other hand clearly denotes its "
            "current status so that users are not left "
            "wondering if the system is functional."
        )

    ], style={
        "marginTop": "30px",
        "padding": "20px",
        "backgroundColor": "#1F1F1F",
        "borderRadius": "12px"
    }),

])

# ------------------------------------------------------------

nudging_tab = html.Div([
    html.H2("Nudging"),

    html.P(
        "This tab demonstrates how default choices "
        "influence user decisions."
    ),

    html.Div([
        html.Label("Recommended Settings"),

        dcc.Checklist(
            options=[
                {
                    "label": "Enable Healthy Notifications",
                    "value": "healthy"
                },
                {
                    "label": "Enable Productivity Mode",
                    "value": "productivity"
                }
            ],

            # Pre-selected defaults demonstrate nudging
            value=["healthy"],

            style={"marginTop": "20px"}
        )
    ], className="card"),

    html.Div([

        html.H3("Discussion"),

        html.P(
            "Users are more likely to accept pre-selected "
            "options than read a long list of options even "
            "if it may be the healthiest option. By "
            "making healthy options the default, we reduce "
            "cognitive load on the user."
        )

    ], style={
        "marginTop": "30px",
        "padding": "20px",
        "backgroundColor": "#1F1F1F",
        "borderRadius": "12px"
    }),

])

# ============================================================
# MAIN LAYOUT
# ============================================================

app.layout = html.Div([

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    html.Div([
        html.H1(
            "Human-Computer Interaction Principles",
            style={
                "margin": "0",
                "padding": "20px"
            }
        )
    ], style={
        "backgroundColor": "#111",
        "borderBottom": "2px solid #333"
    }),

    # --------------------------------------------------------
    # PERMANENT TAB NAVIGATION
    # --------------------------------------------------------

    dcc.Tabs(

        id="main-tabs",

        value="tab-uncanny",

        children=[

            dcc.Tab(
                label="Uncanny Valley",
                value="tab-uncanny",
                children=uncanny_tab
            ),

            dcc.Tab(
                label="Typography",
                value="tab-typography",
                children=typography_tab
            ),

            dcc.Tab(
                label="Performance vs Preference",
                value="tab-performance",
                children=performance_tab
            ),

            dcc.Tab(
                label="Visibility and Feedback",
                value="tab-feedback",
                children=feedback_tab
            ),

            dcc.Tab(
                label="Nudging",
                value="tab-nudging",
                children=nudging_tab
            ),
        ],

        colors={
            "border": "#333",
            "primary": "#00CC96",
            "background": "#111"
        }
    ),

], style={
    "backgroundColor": "#181818",
    "color": "white",
    "minHeight": "100vh",
    "padding": "0",
    "margin": "0",
    "fontFamily": "Arial"
})

# ============================================================
# RUN SERVER
# ============================================================

if __name__ == "__main__":
    app.run(debug=True)

