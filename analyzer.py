
def top_players(df):
    print("\nTop 10 Player of the Match:")
    print(df['player_of_match'].value_counts().head(10))
