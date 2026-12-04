from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights


rs=search_flights("Plan a 7 days Japan trip from Bangladesh")
print(rs)