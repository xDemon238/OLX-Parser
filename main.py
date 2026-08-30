import json
from modules.DB import add_to_db, get_all_links, delete_record
from modules.soup import get_soup
from modules.date import get_today

DEFAULT_PHOTO = 'https://www.apple.com/newsroom/images/live-action/wwdc-2023/standard/privacy/Apple-WWDC23-privacy-logo-230605_big.jpg.large.jpg'


def get_olx_records():
    with open('settings.json', 'r', encoding='utf-8') as file:
        settings = json.load(file)

    main_soup = get_soup(settings['url'])
    if not main_soup:
        print("Не удалось загрузить главную страницу OLX.")
        return []

    elements = main_soup.find_all('div', class_="css-l9drzq")
    count_limit = settings.get('count', len(elements))
    elements = elements[:count_limit]

    existing_links = get_all_links()
    links_to_remove = set(existing_links)
    records = []

    for item in elements:
        info_block = item.find('div', class_='css-1apmciz')
        if not info_block:
            continue

        title_block = info_block.find('div', class_='css-u2ayx9')
        link_tag = title_block.find('a', class_='css-z3gu2d') if title_block else None

        if not link_tag or not link_tag.get('href'):
            continue

        product_link = f"https://www.olx.ua{link_tag.get('href')}"
        product_name = link_tag.text.strip()

        if product_link in links_to_remove:
            links_to_remove.remove(product_link)
            continue

        money_block = title_block.find('p', class_='css-13afqrm')
        money = money_block.text.split('.') if money_block else ['*****', '']

        footer_block = info_block.find('p', class_='css-1mwdrlh')
        footer = footer_block.text.split(' - ') if footer_block else ['', '']

        product_status_tag = info_block.find('span', class_='css-up4xui')
        product_status = product_status_tag.text.strip() if product_status_tag else ''

        product_price = money[0]
        product_sale = money[1] if len(money) > 1 and money[1] else ' '
        product_locate = footer[0]
        product_date = footer[1] if len(footer) > 1 and ':' not in footer[1] else get_today()

        detail_soup = get_soup(product_link)
        if detail_soup:
            photo_tag = detail_soup.find('div', class_='swiper-zoom-container')
            product_photo = photo_tag.find('img')['src'] if photo_tag and photo_tag.find('img') else DEFAULT_PHOTO

            owner_tag = detail_soup.find('h4', class_='css-1lcz6o7')
            product_owner = owner_tag.text.strip() if owner_tag else 'Anonymous'

            info_tag = detail_soup.find('div', class_='css-1o924a9')
            product_info = info_tag.text.strip() if info_tag else '-NO INFO-'
        else:
            product_photo = DEFAULT_PHOTO
            product_owner = 'Anonymous'
            product_info = '-NO INFO-'

        record_data = [
            product_name, product_link, product_price, product_status,
            product_sale, product_locate, product_date, product_photo,
            product_owner, product_info
        ]

        records.append(record_data)
        add_to_db(record_data)
        print(f"Добавлено: {product_name} | {product_link}")

    for old_link in links_to_remove:
        delete_record(old_link)
        print(f"Удалено из БД (актуальность истекла): {old_link}")

    return records


get_olx_records()