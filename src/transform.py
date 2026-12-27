#transform
import logging 
import pandas as pd

logger = logging.getLogger(__name__)


def transform(df):
    try : 
        df = pd.json_normalize(df)
        df = df.drop(columns=["forks", "open_issues"], errors="ignore")
        df = df.rename(columns={
                "id": "repo_id",
                "owner.login": "owner",
                "license.name": "license",
                "stargazers_count": "stars",
                "forks_count": "forks",
                "open_issues_count": "open_issues"
            }, errors="ignore")
        
        # text -> real dates
        df["created_at"] = pd.to_datetime(df["created_at"])
        df["updated_at"] = pd.to_datetime(df["updated_at"])
        
        # fill blanks
        df["license"] = df["license"].fillna("Unknown")
        df["language"] = df["language"].fillna("Unknown")
        
        # new useful columns
        df["age_years"] = ((pd.Timestamp.now(tz="UTC") - df["created_at"]).dt.days / 365).round(1)
        df["stars_per_year"] = (df["stars"] / df["age_years"]).round(0)
        df["forks_per_star"] = (df["forks"] / df["stars"]).round(2)
        
            # most popular first
        df = df.sort_values("stars", ascending=False)
    
        df = df[[
            "repo_id", "name", "full_name", "owner", "license", "language",
            "stars", "forks", "open_issues", "created_at", "updated_at",
            "age_years", "stars_per_year", "forks_per_star",
        ]]

        print(df.to_string(index=False))
        df.to_csv("repos_clean.csv", index=False)
        return  df
    
    except KeyError: 
      logger.exception("the transformation process failed")
      raise