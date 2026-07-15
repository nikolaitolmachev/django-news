def translit_to_eng(s: str) -> str:
    d = {'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd',
         'е': 'e', 'ё': 'yo', 'ж': 'zh', 'з': 'z', 'и': 'i', 'к': 'k',
         'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r',
         'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'h', 'ц': 'c', 'ч': 'ch',
         'ш': 'sh', 'щ': 'shch', 'ь': '', 'ы': 'y', 'ъ': '', 'э': 'r', 'ю': 'yu', 'я': 'ya'}
    return "".join(map(lambda x: d[x] if d.get(x, False) else x, s.lower()))


class DataMixin:
    paginate_by = 5
    title_page = None
    category_selected = None

    def get_context_data(self, **kwargs):
        # super() resolves to the next class in MRO (e.g. ListView -> ContextMixin)
        # noinspection PyUnresolvedReferences
        context = super().get_context_data(**kwargs)
        return self.get_mixin_context(context)

    def get_mixin_context(self, context, **kwargs):
        context['category_selected'] = None
        if self.title_page is not None:
            context['title'] = self.title_page
        if self.category_selected is not None:
            context['category_selected'] = self.category_selected
        context.update(kwargs)
        return context
