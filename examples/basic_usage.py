"""
Basic usage examples for bccr-exchange-rates library.

This file demonstrates the most common use cases for the library.
"""

from bccr_exchange_rates import (
    get_current_rates,
    get_rates_by_date,
    search_entities,
    get_entity_by_name,
    BCCRError
)


def example_current_rates():
    """Get current exchange rates from all entities."""
    print("=" * 60)
    print("Example 1: Get Current Rates")
    print("=" * 60)

    try:
        rates = get_current_rates()
        print(f"\nFound {len(rates)} entities with current rates\n")

        # Display first 5 entities
        for entity in rates[:5]:
            print(f"{entity['entity_name']:30} | "
                  f"Buy: ₡{entity['buy_rate']:>7.2f} | "
                  f"Sell: ₡{entity['sell_rate']:>7.2f} | "
                  f"Spread: ₡{entity['spread']:>5.2f}")

        print(f"\n... and {len(rates) - 5} more entities")

    except BCCRError as e:
        print(f"Error: {e}")


def example_hierarchical_format():
    """Get rates grouped by entity type."""
    print("\n" + "=" * 60)
    print("Example 2: Get Rates Grouped by Type")
    print("=" * 60)

    try:
        rates_by_type = get_current_rates(format="hierarchical")

        for entity_type, entities in rates_by_type.items():
            print(f"\n{entity_type} ({len(entities)} entities):")
            for entity in entities[:3]:  # Show first 3 of each type
                if entity['buy_rate'] and entity['sell_rate']:
                    print(f"  - {entity['entity_name']:25} | "
                          f"Buy: ₡{entity['buy_rate']:.2f} | "
                          f"Sell: ₡{entity['sell_rate']:.2f}")

    except BCCRError as e:
        print(f"Error: {e}")


def example_historical_rates():
    """Get exchange rates for a specific date."""
    print("\n" + "=" * 60)
    print("Example 3: Get Historical Rates")
    print("=" * 60)

    target_date = "2025-11-01"

    try:
        rates = get_rates_by_date(target_date)
        print(f"\nRates for {target_date}:")
        print(f"Total entities: {len(rates)}\n")

        # Show a few examples
        for entity in rates[:5]:
            print(f"{entity['entity_name']:30} | "
                  f"Buy: ₡{entity['buy_rate']:>7.2f} | "
                  f"Sell: ₡{entity['sell_rate']:>7.2f}")

    except BCCRError as e:
        print(f"Error: {e}")


def example_search_entities():
    """Search for specific entities."""
    print("\n" + "=" * 60)
    print("Example 4: Search for Entities")
    print("=" * 60)

    try:
        # Search for all banks
        print("\nSearching for 'Banco'...")
        banks = search_entities("Banco")
        print(f"Found {len(banks)} banks:")
        for bank in banks[:5]:
            print(f"  - {bank['entity_name']}")

        # Search for financial companies
        print("\nSearching for 'Financiera'...")
        financieras = search_entities("Financiera")
        print(f"Found {len(financieras)} financial companies:")
        for fin in financieras:
            print(f"  - {fin['entity_name']}: Buy ₡{fin['buy_rate']:.2f}, Sell ₡{fin['sell_rate']:.2f}")

    except BCCRError as e:
        print(f"Error: {e}")


def example_specific_entity():
    """Get rates for specific entities."""
    print("\n" + "=" * 60)
    print("Example 5: Get Specific Entities")
    print("=" * 60)

    entities_to_find = ["MultiMoney", "ARI", "Banco Nacional"]

    for name in entities_to_find:
        try:
            entity = get_entity_by_name(name)
            if entity:
                print(f"\n{entity['entity_name']}:")
                print(f"  Type:        {entity['entity_type']}")
                print(f"  Buy Rate:    ₡{entity['buy_rate']:.2f}")
                print(f"  Sell Rate:   ₡{entity['sell_rate']:.2f}")
                print(f"  Spread:      ₡{entity['spread']:.2f}")
                print(f"  Last Update: {entity['last_update']}")
            else:
                print(f"\n{name}: Not found")

        except BCCRError as e:
            print(f"Error getting {name}: {e}")


def example_rate_analysis():
    """Analyze exchange rates - find best buy/sell rates."""
    print("\n" + "=" * 60)
    print("Example 6: Rate Analysis - Find Best Rates")
    print("=" * 60)

    try:
        rates = get_current_rates()

        # Filter entities with both buy and sell rates
        complete_rates = [r for r in rates if r['buy_rate'] and r['sell_rate']]

        # Find best buy rate (highest - best for selling dollars)
        best_buy = max(complete_rates, key=lambda x: x['buy_rate'])
        print(f"\nBest BUY rate (selling USD):")
        print(f"  {best_buy['entity_name']}: ₡{best_buy['buy_rate']:.2f}")

        # Find best sell rate (lowest - best for buying dollars)
        best_sell = min(complete_rates, key=lambda x: x['sell_rate'])
        print(f"\nBest SELL rate (buying USD):")
        print(f"  {best_sell['entity_name']}: ₡{best_sell['sell_rate']:.2f}")

        # Find lowest spread
        best_spread = min(complete_rates, key=lambda x: x['spread'])
        print(f"\nLowest spread:")
        print(f"  {best_spread['entity_name']}: ₡{best_spread['spread']:.2f}")

        # Calculate averages
        avg_buy = sum(r['buy_rate'] for r in complete_rates) / len(complete_rates)
        avg_sell = sum(r['sell_rate'] for r in complete_rates) / len(complete_rates)
        avg_spread = sum(r['spread'] for r in complete_rates) / len(complete_rates)

        print(f"\nMarket Averages:")
        print(f"  Average Buy Rate:  ₡{avg_buy:.2f}")
        print(f"  Average Sell Rate: ₡{avg_sell:.2f}")
        print(f"  Average Spread:    ₡{avg_spread:.2f}")

    except BCCRError as e:
        print(f"Error: {e}")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("BCCR Exchange Rates Library - Usage Examples")
    print("=" * 60)

    example_current_rates()
    example_hierarchical_format()
    example_historical_rates()
    example_search_entities()
    example_specific_entity()
    example_rate_analysis()

    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
