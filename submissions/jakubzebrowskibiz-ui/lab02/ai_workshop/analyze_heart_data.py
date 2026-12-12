from pathlib import Path

import pandas as pd


def find_data_file(name: str = 'churn.csv') -> Path:
    """Znajdź data/<name> idąc w górę od tego pliku (działa z labs/ i z submissions/)."""
    for parent in Path(__file__).resolve().parents:
        candidate = parent / 'data' / name
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f'Nie znaleziono data/{name}')


def load_data(path) -> pd.DataFrame:
    return pd.read_csv(path)


def basic_report(df: pd.DataFrame, target: str = 'churned') -> dict:
    return {
        'rows': len(df),
        'columns': len(df.columns),
        'missing_values': int(df.isna().sum().sum()),
        'target_distribution': df[target].value_counts().to_dict() if target in df.columns else {}
    }


def extended_report(df: pd.DataFrame, target: str = 'churned', by: str = 'contract') -> dict:
    """Raport podstawowy + braki per kolumna, średnie liczbowe i odsetek rezygnacji per grupa."""
    report = basic_report(df, target)
    report['missing_by_column'] = {c: int(n) for c, n in df.isna().sum().items() if n}
    report['numeric_means'] = df.select_dtypes('number').mean().round(2).to_dict()
    if target in df.columns:
        report['target_rate'] = round(float(df[target].mean()), 3)
        if by in df.columns:
            report[f'target_rate_by_{by}'] = (
                df.groupby(by)[target].mean().round(3).sort_values(ascending=False).to_dict()
            )
    return report


if __name__ == '__main__':
    data = load_data(find_data_file())
    for key, value in extended_report(data).items():
        print(f'{key}: {value}')
