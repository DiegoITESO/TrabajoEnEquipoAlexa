from util import logger

class LibraryService:
    def __init__(self, db_manager, user):
        self.db_manager = db_manager
        self.user = user
    ...

class LoanService:
    def __init__(self, db_manager, user):
        ...

class PaginationService:
    @staticmethod
    def paginate(items, page, page_size):
        ...

class SyncService:
    ...