import os
from cudatext import *
import random
import locale
import textwrap

class Command:
    fn_config = None
    wrap_width = 25

    def __init__(self):
        self.fn_config = os.path.join(app_path(APP_DIR_SETTINGS), 'cuda_aphorisms_treecode.ini')
        self.wrap_width = self.get_wrap_width()
        self.h_tree = app_proc(PROC_GET_CODETREE, '')
        self.lexer_def = 'aphorism'
        if not lexer_proc(LEXER_ADD_VIRTUAL, (self.lexer_def, '', '', '', '')):
            print(f'error: cannot add virtual lexer "{self.lexer_def}"')

    def get_wrap_width(self):
        wrap_width = ini_read(self.fn_config, 'options', 'wrap_width', '-')
        if (wrap_width == '-'):
            ini_write(self.fn_config, 'options', 'wrap_width', str(self.wrap_width))
            wrap_width = self.wrap_width

        return wrap_width

    def update_tree(self):
        ed.set_prop(PROP_CODETREE, False)
        tree_proc(self.h_tree, TREE_ITEM_DELETE, 0)
        res = self.get_random_line()
        if res:
            for line in res:
                tree_proc(self.h_tree, TREE_ITEM_ADD, 0, index = -1, text = line)

    def check_and_update(self):
        if ed.get_prop(PROP_LEXER_FILE) == '':
            ed.set_prop(PROP_LEXER_FILE, self.lexer_def + ' ^')
        if ed.get_prop(PROP_LEXER_FILE) == self.lexer_def + ' ^':
            self.update_tree()

    def on_open(self, ed_self):
        self.check_and_update()

    def on_tab_change(self, ed_self):
        self.check_and_update()

    def get_random_line(self):
        fn = 'data_ru.txt' if 'ru' in locale.getlocale()[0] else 'data_en.txt'
        path = os.path.dirname(os.path.realpath(__file__)) + os.sep + fn
        if os.path.isfile(path):
            with open(path, 'r', encoding = 'utf-8') as file:
                lines = file.readlines()
                if not lines:
                    return None
                line = random.choice(lines).rstrip('\n')
                res = []
                for line_ in textwrap.wrap(line, width=int(self.wrap_width), break_long_words=False):
                    res.append(line_)

                return res
        else:
            print(f'error: file "{fn}" not found')

    def config(self):
        file_open(self.fn_config)
