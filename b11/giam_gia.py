"""Áp dụng giảm giá hàng loạt cho gian hàng trên Shopee."""


def discounted_price(price, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    raw_after_discount = price * (100 - percent) // 100
    rounded_thousand = (raw_after_discount // 1000) * 1000

    if rounded_thousand < 1000:
        return 1000
    return rounded_thousand


def apply_discount_in_place(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    result = []
    for p in prices:
        result.append(discounted_price(p, percent))
    return result


def total_after_discount(prices, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    total = 0
    for p in prices:
        total += discounted_price(p, percent)
    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))
    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
    print("Giá sau khi áp dụng:", prices)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
    try:
        discounted_copy(prices, 95)
    except ValueError as error:
        print("Giảm 95%:", error)