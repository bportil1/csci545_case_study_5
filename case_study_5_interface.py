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
# SIMPLE PLACEHOLDER FIGURES
# ============================================================

blank_fig = go.Figure()
blank_fig.update_layout(
    template="plotly_dark",
    height=300,
    margin=dict(l=20, r=20, t=40, b=20)
)

# ============================================================
# TAB CONTENTS
# ============================================================

'''
uncanny_fig = go.Figure()

uncanny_fig.add_scatter(
    x=[1, 2, 3],
    y=[8, 4, 9],
    mode="lines+markers",
    name="Comfort Level"
)

uncanny_fig.update_layout(
    title="Human Realism vs Comfort",
    xaxis_title="AI Human Realism",
    yaxis_title="User Comfort",
    template="plotly_dark",
    height=350
)
'''

uncanny_tab = html.Div([

    html.H2("Uncanny Valley"),

    html.P(
        "This demonstration compares robotic responses "
        "with awkward human-like AI behavior."
    ),

    # --------------------------------------------------------
    # CHAT DEMO SECTION
    # --------------------------------------------------------

    html.Div([

        # ROBOTIC RESPONSE
        html.Div([

            html.H3("Clearly Artificial"),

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

            html.H3("Almost Human"),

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

        html.H3("Why This Feels Uncomfortable"),

        html.P(
            "The second response attempts to imitate "
            "human hesitation and emotion, but does not "
            "behave naturally enough to feel fully human. "
            "This mismatch can create discomfort known as "
            "the Uncanny Valley effect."
        )

    ], style={
        "marginTop": "30px",
        "padding": "20px",
        "backgroundColor": "#1F1F1F",
        "borderRadius": "12px"
    }),

    # --------------------------------------------------------
    # GRAPH
    # --------------------------------------------------------

    #dcc.Graph(figure=uncanny_fig)

], style={
    "padding": "20px"
})

'''
uncanny_tab = html.Div([
    html.H2("Uncanny Valley"),
    html.P(
        "This tab demonstrates discomfort caused by "
        "near-human digital representations."
    ),

    html.Div([
        html.Div([
            html.H3("Cartoon"),
            html.Div("🙂", style={"fontSize": "80px"})
        ], className="card"),

        html.Div([
            html.H3("Robot"),
            html.Div("🤖", style={"fontSize": "80px"})
        ], className="card"),

        html.Div([
            html.H3("Almost Human"),
            html.Div("😐", style={
                "fontSize": "80px",
                "filter": "grayscale(100%)"
            })
        ], className="card"),
    ], style={
        "display": "flex",
        "gap": "20px"
    }),

    dcc.Graph(figure=blank_fig)
])
'''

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

    dcc.Graph(figure=blank_fig)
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
            html.Button("Quick Action")
        ], className="card"),

        html.Div([
            html.H3("Fancy Preferred UI"),
            html.Button(
                "Animated Action",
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

    dcc.Graph(figure=blank_fig)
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

    dcc.Graph(figure=blank_fig)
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

    dcc.Graph(figure=blank_fig)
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

