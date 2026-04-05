"""
International market configuration for BRICS, NATO, and USA markets.
Defines country mappings, indices, and sample stocks for each region.
"""

# BRICS Countries (11 members as of 2024)
BRICS_COUNTRIES = {
    "Brazil": {
        "code": "BR",
        "index": "^BVSP",
        "index_name": "Bovespa",
        "currency": "BRL",
        "suffix": ".SA",
        "sample_stocks": ["PETR4.SA", "VALE3.SA", "ITUB4.SA", "BBDC4.SA", "ABEV3.SA", "WEGE3.SA"],
        "etfs": ["EWZ", "BRZU"]
    },
    "Russia": {
        "code": "RU",
        "index": "^IMOEX.ME",
        "index_name": "MOEX",
        "currency": "RUB",
        "suffix": ".ME",
        "sample_stocks": ["SBER.ME", "GAZP.ME", "LKOH.ME", "GMKN.ME", "YNDX.ME"],
        "etfs": ["RSX", "ERUS"],
        "note": "Limited data due to sanctions"
    },
    "India": {
        "code": "IN",
        "index": "^NSEI",
        "index_name": "Nifty 50",
        "currency": "INR",
        "suffix": ".NS",
        "sample_stocks": ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "BHARTIARTL.NS", "ITC.NS"],
        "etfs": ["INDA", "MINDX", "SMIN"]
    },
    "China": {
        "code": "CN",
        "index": "^SSEC",
        "index_name": "SSE Composite",
        "currency": "CNY",
        "suffix": ".SS",
        "sample_stocks": ["600519.SS", "601398.SS", "601857.SS", "601288.SS", "601988.SS"],
        "etfs": ["ASHR", "MCHI", "KWEB"]
    },
    "Hong Kong": {
        "code": "HK",
        "index": "^HSI",
        "index_name": "Hang Seng",
        "currency": "HKD",
        "suffix": ".HK",
        "sample_stocks": ["0700.HK", "3690.HK", "2318.HK", "1299.HK", "0883.HK"],
        "etfs": ["EWH", "FLHK"]
    },
    "South Africa": {
        "code": "ZA",
        "index": "^J200.JO",
        "index_name": "JSE Top 40",
        "currency": "ZAR",
        "suffix": ".JO",
        "sample_stocks": ["AGL.JO", "SOL.JO", "CFR.JO", "MTN.JO", "SHP.JO"],
        "etfs": ["EZA", "AFK"]
    },
    "Egypt": {
        "code": "EG",
        "index": "^CASE30",
        "index_name": "EGX 30",
        "currency": "EGP",
        "suffix": ".CA",
        "sample_stocks": ["COMI.CA", "HRHO.CA"],
        "etfs": ["EGPT"]
    },
    "Saudi Arabia": {
        "code": "SA",
        "index": "^TASI",
        "index_name": "Tadawul All Share",
        "currency": "SAR",
        "suffix": ".SR",
        "sample_stocks": ["2222.SR", "2010.SR", "1120.SR", "7010.SR"],
        "etfs": ["KSA"]
    },
    "UAE": {
        "code": "AE",
        "index": "^ADI",
        "index_name": "Abu Dhabi Index",
        "currency": "AED",
        "suffix": ".AD",
        "sample_stocks": ["FAB.AD", "ADCB.AD", "TAQA.AD"],
        "etfs": []
    },
    "Argentina": {
        "code": "AR",
        "index": "^MERV",
        "index_name": "MERVAL",
        "currency": "ARS",
        "suffix": ".BA",
        "sample_stocks": ["GGAL.BA", "YPF.BA", "PAMP.BA", "TXAR.BA"],
        "etfs": ["ARGT"]
    },
    "Ethiopia": {
        "code": "ET",
        "index": None,
        "index_name": "Limited Data",
        "currency": "ETB",
        "suffix": "",
        "sample_stocks": [],
        "etfs": [],
        "note": "Very limited Yahoo Finance data"
    },
    "Iran": {
        "code": "IR",
        "index": "^TEDPIX",
        "index_name": "TEDPIX",
        "currency": "IRR",
        "suffix": "",
        "sample_stocks": [],
        "etfs": [],
        "note": "Very limited Yahoo Finance data"
    }
}

# NATO Countries (32 members)
NATO_COUNTRIES = {
    "USA": {
        "code": "US",
        "index": "^GSPC",
        "index_name": "S&P 500",
        "currency": "USD",
        "suffix": "",
        "sample_stocks": ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "META", "BRK-B"],
        "etfs": ["SPY", "QQQ", "DIA", "IWM", "VTI"],
        "indices": ["^GSPC", "^DJI", "^IXIC", "^RUT"]
    },
    "United Kingdom": {
        "code": "GB",
        "index": "^FTSE",
        "index_name": "FTSE 100",
        "currency": "GBP",
        "suffix": ".L",
        "sample_stocks": ["SHEL.L", "AZN.L", "ULVR.L", "HSBA.L", "BP.L", "RIO.L"],
        "etfs": ["ISF.L", "VUKE.L", "EWU"]
    },
    "Germany": {
        "code": "DE",
        "index": "^GDAXI",
        "index_name": "DAX",
        "currency": "EUR",
        "suffix": ".DE",
        "sample_stocks": ["SAP.DE", "SIE.DE", "ALV.DE", "AIR.DE", "DTE.DE", "BAS.DE"],
        "etfs": ["EXS1.DE", "EWG"]
    },
    "France": {
        "code": "FR",
        "index": "^FCHI",
        "index_name": "CAC 40",
        "currency": "EUR",
        "suffix": ".PA",
        "sample_stocks": ["MC.PA", "OR.PA", "SAN.PA", "AIR.PA", "TTE.PA", "BNP.PA"],
        "etfs": ["CAC.PA", "EWQ"]
    },
    "Canada": {
        "code": "CA",
        "index": "^GSPTSE",
        "index_name": "S&P/TSX",
        "currency": "CAD",
        "suffix": ".TO",
        "sample_stocks": ["RY.TO", "TD.TO", "ENB.TO", "SHOP.TO", "SU.TO"],
        "etfs": ["XIC.TO", "HXT.TO", "EWC"]
    },
    "Italy": {
        "code": "IT",
        "index": "^FTSEMIB",
        "index_name": "FTSE MIB",
        "currency": "EUR",
        "suffix": ".MI",
        "sample_stocks": ["ISP.MI", "UCG.MI", "ENEL.MI", "G.MI", "TIT.MI"],
        "etfs": ["EMIM.L", "EWI"]
    },
    "Spain": {
        "code": "ES",
        "index": "^IBEX",
        "index_name": "IBEX 35",
        "currency": "EUR",
        "suffix": ".MC",
        "sample_stocks": ["ITX.MC", "SAN.MC", "BBVA.MC", "TEF.MC", "REP.MC"],
        "etfs": ["EWP"]
    },
    "Netherlands": {
        "code": "NL",
        "index": "^AEX",
        "index_name": "AEX",
        "currency": "EUR",
        "suffix": ".AS",
        "sample_stocks": ["ASML.AS", "ING.AS", "UNA.AS", "RDSA.AS", "PHIA.AS"],
        "etfs": ["EWN"]
    },
    "Belgium": {
        "code": "BE",
        "index": "^BFX",
        "index_name": "BEL 20",
        "currency": "EUR",
        "suffix": ".BR",
        "sample_stocks": ["ABI.BR", "ELI.BR", "KBC.BR", "UCB.BR", "SOLB.BR"],
        "etfs": ["EWK"]
    },
    "Norway": {
        "code": "NO",
        "index": "^OBX",
        "index_name": "OBX",
        "currency": "NOK",
        "suffix": ".OL",
        "sample_stocks": ["EQNR.OL", "NHY.OL", "TEL.OL", "YAR.OL", "SALM.OL"],
        "etfs": ["NORW"]
    },
    "Denmark": {
        "code": "DK",
        "index": "^OMXC25",
        "index_name": "OMX Copenhagen 25",
        "currency": "DKK",
        "suffix": ".CO",
        "sample_stocks": ["NOVO-B.CO", "VWS.CO", "MAERSK-B.CO", "PNDORA.CO"],
        "etfs": ["EDEN"]
    },
    "Sweden": {
        "code": "SE",
        "index": "^OMX",
        "index_name": "OMX Stockholm 30",
        "currency": "SEK",
        "suffix": ".ST",
        "sample_stocks": ["ERIC-B.ST", "VOLV-B.ST", "HM-B.ST", "SEB-A.ST", "SAND.ST"],
        "etfs": ["EWD"]
    },
    "Poland": {
        "code": "PL",
        "index": "^WIG20",
        "index_name": "WIG20",
        "currency": "PLN",
        "suffix": ".WA",
        "sample_stocks": ["PKN.WA", "KGH.WA", "PZU.WA", "PEO.WA", "DNP.WA"],
        "etfs": ["EPOL"]
    },
    "Turkey": {
        "code": "TR",
        "index": "^XU100",
        "index_name": "BIST 100",
        "currency": "TRY",
        "suffix": ".IS",
        "sample_stocks": ["THYAO.IS", "GARAN.IS", "KCHOL.IS", "SAHOL.IS", "BIMAS.IS"],
        "etfs": ["TUR"]
    },
    "Czech Republic": {
        "code": "CZ",
        "index": "^PX",
        "index_name": "PX",
        "currency": "CZK",
        "suffix": ".PR",
        "sample_stocks": ["CEZ.PR", "KB.PR", "ERSTE.PR"],
        "etfs": ["FLCH"]
    },
    "Portugal": {
        "code": "PT",
        "index": "^PSI20",
        "index_name": "PSI 20",
        "currency": "EUR",
        "suffix": ".LS",
        "sample_stocks": ["GALP.LS", "EDP.LS", "JMT.LS"],
        "etfs": ["PGAL"]
    },
    "Greece": {
        "code": "GR",
        "index": "^GD",
        "index_name": "ATHEX",
        "currency": "EUR",
        "suffix": ".AT",
        "sample_stocks": ["OPAP.AT", "PPC.AT", "HTO.AT"],
        "etfs": ["GREK"]
    },
    "Hungary": {
        "code": "HU",
        "index": "^BUX",
        "index_name": "BUX",
        "currency": "HUF",
        "suffix": ".BD",
        "sample_stocks": ["MOL.BD", "OTP.BD", "RICHT.BD"],
        "etfs": []
    },
    "Australia": {
        "code": "AU",
        "index": "^AXJO",
        "index_name": "ASX 200",
        "currency": "AUD",
        "suffix": ".AX",
        "sample_stocks": ["BHP.AX", "CBA.AX", "CSL.AX", "WBC.AX", "NAB.AX"],
        "etfs": ["VAS.AX", "EWA"]
    },
    "Japan": {
        "code": "JP",
        "index": "^N225",
        "index_name": "Nikkei 225",
        "currency": "JPY",
        "suffix": ".T",
        "sample_stocks": ["7203.T", "6758.T", "9984.T", "8306.T", "6861.T"],
        "etfs": ["EWJ", "HEWJ", "FLJP"]
    },
    "South Korea": {
        "code": "KR",
        "index": "^KS11",
        "index_name": "KOSPI",
        "currency": "KRW",
        "suffix": ".KS",
        "sample_stocks": ["005930.KS", "000660.KS", "035420.KS", "207940.KS"],
        "etfs": ["EWY"]
    }
}

# Additional NATO countries with limited data
NATO_ADDITIONAL = {
    "Albania": {"code": "AL", "note": "Limited data"},
    "Bulgaria": {"code": "BG", "index": "^SOFIX", "suffix": ".BG"},
    "Croatia": {"code": "HR", "index": "^CROBEX", "suffix": ".ZA"},
    "Estonia": {"code": "EE", "note": "Limited data"},
    "Finland": {"code": "FI", "index": "^OMXH25", "suffix": ".HE"},
    "Iceland": {"code": "IS", "note": "Limited data"},
    "Latvia": {"code": "LV", "note": "Limited data"},
    "Lithuania": {"code": "LT", "note": "Limited data"},
    "Luxembourg": {"code": "LU", "note": "Limited data"},
    "Montenegro": {"code": "ME", "note": "Limited data"},
    "North Macedonia": {"code": "MK", "note": "Limited data"},
    "Romania": {"code": "RO", "index": "^BET", "suffix": ".RO"},
    "Slovakia": {"code": "SK", "note": "Limited data"},
    "Slovenia": {"code": "SI", "note": "Limited data"}
}

# Major Global Indices for Comparison
GLOBAL_INDICES = {
    "Americas": {
        "S&P 500": "^GSPC",
        "Dow Jones": "^DJI",
        "Nasdaq": "^IXIC",
        "TSX (Canada)": "^GSPTSE",
        "Bovespa (Brazil)": "^BVSP",
        "MERVAL (Argentina)": "^MERV"
    },
    "Europe": {
        "Euro Stoxx 50": "^STOXX50E",
        "FTSE 100 (UK)": "^FTSE",
        "DAX (Germany)": "^GDAXI",
        "CAC 40 (France)": "^FCHI",
        "FTSE MIB (Italy)": "^FTSEMIB",
        "IBEX 35 (Spain)": "^IBEX",
        "AEX (Netherlands)": "^AEX",
        "SMI (Switzerland)": "^SSMI"
    },
    "Asia Pacific": {
        "Nikkei 225 (Japan)": "^N225",
        "Hang Seng (Hong Kong)": "^HSI",
        "SSE Composite (China)": "^SSEC",
        "ASX 200 (Australia)": "^AXJO",
        "KOSPI (Korea)": "^KS11",
        "Nifty 50 (India)": "^NSEI",
        "Straits Times (Singapore)": "^STI",
        "Taiwan Weighted": "^TWII"
    },
    "Emerging": {
        "MOEX (Russia)": "^IMOEX.ME",
        "BIST 100 (Turkey)": "^XU100",
        "WIG20 (Poland)": "^WIG20",
        "JSE (South Africa)": "^J200.JO",
        "Tadawul (Saudi)": "^TASI",
        "EGX 30 (Egypt)": "^CASE30"
    }
}

# Region ETFs for broad exposure
REGION_ETFS = {
    "BRICS": ["BKF", "EEB"],
    "Europe": ["VGK", "IEV", "EZU"],
    "Asia": ["VPL", "EPP", "FAX"],
    "Emerging": ["VWO", "EEM", "IEMG"],
    "Developed": ["VEA", "EFA", "IEFA"]
}


def get_countries_by_region(region: str):
    """Get list of countries for a given region."""
    if region == "BRICS":
        return list(BRICS_COUNTRIES.keys())
    elif region == "NATO":
        return list(NATO_COUNTRIES.keys())
    elif region == "USA":
        return ["USA"]
    elif region == "All":
        return list(BRICS_COUNTRIES.keys()) + list(NATO_COUNTRIES.keys())
    return []


def get_country_tickers(country: str, asset_type: str = "mixed"):
    """Get tickers for a specific country."""
    country_data = None

    if country in BRICS_COUNTRIES:
        country_data = BRICS_COUNTRIES[country]
    elif country in NATO_COUNTRIES:
        country_data = NATO_COUNTRIES[country]

    if not country_data:
        return []

    tickers = []

    if asset_type in ["indices", "mixed"] and country_data.get("index"):
        tickers.append(country_data["index"])

    if asset_type in ["stocks", "mixed"]:
        tickers.extend(country_data.get("sample_stocks", [])[:3])  # Limit to 3 stocks

    if asset_type in ["etfs", "mixed"]:
        tickers.extend(country_data.get("etfs", [])[:1])  # Limit to 1 ETF

    return tickers


def get_all_indices():
    """Get all available market indices."""
    indices = {}
    for region, idxs in GLOBAL_INDICES.items():
        indices.update(idxs)
    return indices


def get_country_info(country: str):
    """Get detailed info for a country."""
    if country in BRICS_COUNTRIES:
        return {"region": "BRICS", **BRICS_COUNTRIES[country]}
    elif country in NATO_COUNTRIES:
        return {"region": "NATO", **NATO_COUNTRIES[country]}
    return None
