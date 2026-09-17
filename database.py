from sqlalchemy import create_engine


# =========================================================
# DATABASE CONNECTION
# =========================================================

engine = create_engine(
    "mysql+pymysql://root:abcd1234@localhost/flight_analytics"
)

