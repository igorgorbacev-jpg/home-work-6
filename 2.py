documents = [
    {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
    {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
    {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"}
]

directories = {
    '1': ['2207 876234', '11-2', '5455 028765'],
    '2': ['10006'],
    '3': []
}


# === ЧИСТЫЕ ФУНКЦИИ ДЛЯ ТЕСТИРОВАНИЯ ===

def check_document_existence(doc_number):
    """Проверяет, существует ли документ с заданным номером."""
    return any(doc['number'] == doc_number for doc in documents)


def get_document_owner(doc_number):
    """Возвращает имя владельца документа по номеру или None."""
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return None


def get_all_owners():
    """Возвращает множество всех владельцев документов."""
    return {doc['name'] for doc in documents if 'name' in doc}


def get_document_shelf(doc_number):
    """Возвращает номер полки, где лежит документ, или None."""
    for shelf, docs in directories.items():
        if doc_number in docs:
            return shelf
    return None


def delete_document(doc_number):
    """Удаляет документ из списка и с полки. Возвращает (doc_number, True) при успехе."""
    # Удаляем из documents
    for i, doc in enumerate(documents):
        if doc['number'] == doc_number:
            documents.pop(i)
            break
    else:
        return doc_number, False  # документ не найден

    # Удаляем с полки
    for docs_on_shelf in directories.values():
        if doc_number in docs_on_shelf:
            docs_on_shelf.remove(doc_number)
            break

    return doc_number, True


def move_document(doc_number, new_shelf):
    """Перемещает документ на другую полку. Создаёт полку, если её нет."""
    if new_shelf not in directories:
        directories[new_shelf] = []
    # Удаляем со старой
    for shelf_docs in directories.values():
        if doc_number in shelf_docs:
            shelf_docs.remove(doc_number)
            break
    # Добавляем на новую
    directories[new_shelf].append(doc_number)
    return True


def add_document(doc_number, doc_type, owner_name, shelf_number):
    """Добавляет новый документ и помещает его на полку (создаёт полку, если нужно)."""
    if shelf_number not in directories:
        directories[shelf_number] = []
    documents.append({
        "type": doc_type,
        "number": doc_number,
        "name": owner_name
    })
    directories[shelf_number].append(doc_number)
    return shelf_number


def add_shelf(shelf_number):
    """Добавляет новую полку, если её нет."""
    if shelf_number in directories:
        return shelf_number, False
    directories[shelf_number] = []
    return shelf_number, True


# === ОРИГИНАЛЬНЫЕ ФУНКЦИИ С input/print (для совместимости) ===

def get_doc_owner_name():
    user_doc_number = input('Введите номер документа - ')
    print()
    name = get_document_owner(user_doc_number)
    if name:
        print('Владелец документа - {}'.format(name))
    return name


def get_doc_shelf():
    user_doc_number = input('Введите номер документа - ')
    shelf = get_document_shelf(user_doc_number)
    if shelf:
        print('Документ находится на полке номер {}'.format(shelf))
    return shelf


def delete_doc():
    user_doc_number = input('Введите номер документа - ')
    doc_number, deleted = delete_document(user_doc_number)
    if deleted:
        print('Документ с номером "{}" был успешно удален'.format(doc_number))
    return doc_number, deleted


def move_doc_to_shelf():
    user_doc_number = input('Введите номер документа - ')
    user_shelf_number = input('Введите номер полки для перемещения - ')
    move_document(user_doc_number, user_shelf_number)
    print('Документ номер "{}" был перемещен на полку номер "{}"'.format(user_doc_number, user_shelf_number))


def add_new_doc():
    new_doc_number = input('Введите номер документа - ')
    new_doc_type = input('Введите тип документа - ')
    new_doc_owner_name = input('Введите имя владельца документа- ')
    new_doc_shelf_number = input('Введите номер полки для хранения - ')
    shelf = add_document(new_doc_number, new_doc_type, new_doc_owner_name, new_doc_shelf_number)
    print('\nНа полку "{}" добавлен новый документ:'.format(shelf))
    return shelf


def add_new_shelf(shelf_number=''):
    if not shelf_number:
        shelf_number = input('Введите номер полки - ')
    shelf, added = add_shelf(shelf_number)
    if added:
        print('Добавлена полка "{}"'.format(shelf))
    return shelf, added
