"""Run with Python 3.9+. One long call, constant illustrative gamma."""
def hedge(spot):
    delta = 0.50 + 0.05 * (spot - 100)
    exposure = 100 * delta
    net = exposure - 50
    trade = -net  # positive buys, negative sells
    return delta, exposure, net, trade

if __name__ == "__main__":
    for price in (98, 100, 102):
        delta, exposure, net, trade = hedge(price)
        print(f"${price}: delta {delta:.2f}, net {net:+.0f}, trade {trade:+.0f}")
