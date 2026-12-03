import pandas as pd


def 정제(df):
    cleaned = df.copy()

    # 점수가 비어 있는 행을 삭제하고 점수 열을 정수형으로 맞춘다.
    cleaned = cleaned.dropna(subset=["점수"])
    cleaned["점수"] = cleaned["점수"].astype(int)
    print(len(cleaned))

    # 모든 열이 같은 중복 행을 하나만 남긴다.
    cleaned = cleaned.drop_duplicates()
    print(len(cleaned))

    # 반과 과목 값의 앞뒤 공백을 제거한다.
    cleaned["반"] = cleaned["반"].str.strip()
    cleaned["과목"] = cleaned["과목"].str.strip()
    print(len(cleaned))

    # 점수가 0 이상 100 이하가 아닌 행을 삭제한다.
    cleaned = cleaned[cleaned["점수"].between(0, 100)]
    print(len(cleaned))

    return cleaned


def 반별평균(df):
    반별_통계 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(반별_통계)
    return 반별_통계["mean"]


df = pd.read_csv("scores_2026.csv")
df = 정제(df)
반별_평균값 = 반별평균(df)

df_math = df[df["과목"] == "수학"]
print(len(df_math))

df_1반_90점이상 = df[(df["반"] == "1반") & (df["점수"] >= 90)]

반별_평균 = df.groupby("반")["점수"].mean()
print(반별_평균)

과목_반별_평균 = df.groupby(["과목", "반"])["점수"].mean()
print(과목_반별_평균)

# ① 점수 총합 비교 (두 값이 모두 7484.0으로 같아야 함)
print(df.groupby("반")["점수"].sum().sum())
print(df["점수"].sum())

# ② 데이터 개수 비교 (두 값이 모두 100으로 같아야 함)
print(df.groupby("반")["점수"].count().sum())
print(len(df))