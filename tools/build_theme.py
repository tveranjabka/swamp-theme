"""Swamp: код — Darcula (JetBrains/CLion), окружение — Gruvbox Dark Soft.
Правьте палитры ниже и запускайте: python3 tools/build_theme.py"""
import json, os

# ---------- Gruvbox Dark Soft (окружение) ----------
G = dict(
    bg0="#32302F",   # фон редактора и панелей (bg0_s)
    bgH="#282828",   # чуть темнее: заголовок, неактивные вкладки
    bg1="#3C3836", bg2="#504945", bg3="#665C54", bg4="#7C6F64",
    fg0="#FBF1C7", fg="#EBDBB2", fg2="#D5C4A1", fg3="#BDAE93", fg4="#A89984",
    gray="#928374",
    red="#FB4934", green="#B8BB26", yellow="#FABD2F", blue="#83A598",
    purple="#D3869B", aqua="#8EC07C", orange="#FE8019",
    dred="#CC241D", dgreen="#98971A", dyellow="#D79921", dblue="#458588",
    dpurple="#B16286", daqua="#689D6A", dorange="#D65D0E",
)

# ---------- Darcula (код) ----------
D = dict(
    text="#A9B7C6",        # обычный текст, локальные переменные, параметры
    keyword="#CC7832",     # ключевые слова, ; и ,
    string="#6A8759",
    number="#6897BB",
    comment="#808080",
    doc="#629755",         # doc-комментарии
    function="#FFC66D",    # функции и методы
    field="#9876AA",       # поля, глобальные, enum-константы
    type="#FABD2F",        # классы, структуры, union, enum-типы (жёлтый)
    ns="#B5B6E3",          # namespace (сиреневый)
    typedef="#B9BCD1",
    templ="#20999D",       # параметры шаблонов
    directive="#908B25",   # #include, #define, #pragma, атрибуты
    macro="#BEF28A",       # имена макросов и enum-константы (салатовый)
    var="#EDE5CF",         # переменные и поля классов (бело-кремовый)
    escape="#CC7832",
    label="#A9B7C6",
)
g, d = G, D

colors = {
    "foreground": g["fg"], "descriptionForeground": g["fg4"], "disabledForeground": g["bg4"],
    "focusBorder": g["bg3"], "contrastBorder": "#00000000", "widget.shadow": "#00000055",
    "selection.background": "#689D6A80", "icon.foreground": g["fg2"],
    "errorForeground": g["red"],
    "textLink.foreground": g["blue"], "textLink.activeForeground": g["aqua"],
    "textBlockQuote.background": g["bg1"], "textBlockQuote.border": g["bg3"],
    "textCodeBlock.background": g["bg1"], "textPreformat.foreground": g["yellow"],
    "textSeparator.foreground": g["bg3"],

    # title / menu
    "titleBar.activeBackground": g["bg0"], "titleBar.activeForeground": g["fg"],
    "titleBar.inactiveBackground": g["bg0"], "titleBar.inactiveForeground": g["fg4"],
    "titleBar.border": g["bg1"],
    "menu.background": g["bg0"], "menu.foreground": g["fg"], "menu.border": g["bg2"],
    "menu.selectionBackground": g["bg2"], "menu.selectionForeground": g["fg0"],
    "menu.separatorBackground": g["bg2"],
    "menubar.selectionBackground": g["bg1"], "menubar.selectionForeground": g["fg"],
    "commandCenter.background": g["bg1"], "commandCenter.foreground": g["fg2"],
    "commandCenter.border": g["bg2"], "commandCenter.activeBackground": g["bg2"],

    # activity bar
    "activityBar.background": g["bg0"], "activityBar.foreground": g["fg"],
    "activityBar.inactiveForeground": g["bg4"], "activityBar.border": g["bg1"],
    "activityBar.activeBorder": g["fg"], "activityBar.activeBackground": g["bg1"],
    "activityBarBadge.background": g["dblue"], "activityBarBadge.foreground": g["fg0"],

    # side bar / explorer
    "sideBar.background": g["bg0"], "sideBar.foreground": g["fg2"], "sideBar.border": g["bg1"],
    "sideBarTitle.foreground": g["fg"],
    "sideBarSectionHeader.background": g["bg0"], "sideBarSectionHeader.foreground": g["fg"],
    "sideBarSectionHeader.border": g["bg1"],
    "list.activeSelectionBackground": g["bg2"], "list.activeSelectionForeground": g["fg0"],
    "list.inactiveSelectionBackground": g["bg1"], "list.inactiveSelectionForeground": g["fg"],
    "list.hoverBackground": "#45403D", "list.hoverForeground": g["fg"],
    "list.focusBackground": g["bg2"], "list.focusForeground": g["fg0"],
    "list.focusOutline": "#00000000", "list.inactiveFocusOutline": "#00000000",
    "list.highlightForeground": g["yellow"], "list.dropBackground": g["bg2"],
    "list.errorForeground": g["red"], "list.warningForeground": g["yellow"],
    "tree.indentGuidesStroke": g["bg2"], "tree.inactiveIndentGuidesStroke": g["bg1"],
    "badge.background": g["dblue"], "badge.foreground": g["fg0"],

    # tabs
    "editorGroup.border": g["bg1"], "editorGroup.dropBackground": "#3C383680",
    "editorGroupHeader.tabsBackground": g["bg0"], "editorGroupHeader.tabsBorder": g["bg1"],
    "editorGroupHeader.noTabsBackground": g["bg0"],
    "tab.activeBackground": g["bg1"], "tab.activeForeground": g["fg"],
    "tab.activeBorder": g["dorange"], "tab.activeBorderTop": "#00000000",
    "tab.inactiveBackground": g["bg0"], "tab.inactiveForeground": g["fg4"],
    "tab.hoverBackground": "#45403D", "tab.hoverForeground": g["fg2"],
    "tab.unfocusedActiveBackground": g["bg1"], "tab.unfocusedActiveForeground": g["fg3"],
    "tab.unfocusedActiveBorder": g["bg3"], "tab.unfocusedInactiveForeground": g["bg4"],
    "tab.border": g["bg0"], "tab.lastPinnedBorder": g["bg2"],
    "tab.activeModifiedBorder": g["yellow"],
    "breadcrumb.background": g["bg0"], "breadcrumb.foreground": g["fg4"],
    "breadcrumb.focusForeground": g["fg"], "breadcrumb.activeSelectionForeground": g["fg0"],
    "breadcrumbPicker.background": g["bg0"],

    # editor
    "editor.background": g["bg0"], "editor.foreground": d["text"],
    "editorCursor.foreground": g["fg"],
    "editorLineNumber.foreground": g["bg3"], "editorLineNumber.activeForeground": g["fg3"],
    "editor.lineHighlightBackground": "#3C383690", "editor.lineHighlightBorder": "#00000000",
    "editor.selectionBackground": "#21428399", "editor.inactiveSelectionBackground": "#21428355",
    "editor.selectionHighlightBackground": "#665C5460",
    "editor.wordHighlightBackground": "#665C5460", "editor.wordHighlightStrongBackground": "#83A59840",
    "editor.findMatchBackground": "#D7992166", "editor.findMatchBorder": g["dyellow"],
    "editor.findMatchHighlightBackground": "#D7992133", "editor.findRangeHighlightBackground": "#3C383680",
    "editor.rangeHighlightBackground": "#3C383680",
    "editor.hoverHighlightBackground": "#689D6A30",
    "editorWhitespace.foreground": "#665C5480",
    "editorIndentGuide.background1": "#504945A0", "editorIndentGuide.activeBackground1": g["bg4"],
    "editorRuler.foreground": "#50494580",
    "editorBracketMatch.background": "#665C5480", "editorBracketMatch.border": "#00000000",
    "editorBracketHighlight.foreground1": g["dyellow"], "editorBracketHighlight.foreground2": g["dpurple"],
    "editorBracketHighlight.foreground3": g["dblue"], "editorBracketHighlight.foreground4": g["daqua"],
    "editorBracketHighlight.foreground5": g["dorange"], "editorBracketHighlight.foreground6": g["dgreen"],
    "editorBracketHighlight.unexpectedBracket.foreground": g["red"],
    "editorCodeLens.foreground": g["gray"], "editorLink.activeForeground": g["blue"],
    "editorError.foreground": g["red"], "editorWarning.foreground": g["yellow"],
    "editorInfo.foreground": g["blue"], "editorHint.foreground": g["aqua"],
    "editorInlayHint.background": "#3C3836B0", "editorInlayHint.foreground": g["gray"],
    "editorGutter.background": g["bg0"],
    "editorGutter.addedBackground": g["green"], "editorGutter.modifiedBackground": g["blue"],
    "editorGutter.deletedBackground": g["red"],
    "editorGutter.foldingControlForeground": g["fg4"],
    "editorOverviewRuler.border": "#00000000",
    "editorOverviewRuler.errorForeground": g["red"], "editorOverviewRuler.warningForeground": g["yellow"],
    "editorOverviewRuler.findMatchForeground": g["dyellow"],
    "editorOverviewRuler.addedForeground": g["green"], "editorOverviewRuler.modifiedForeground": g["blue"],
    "editorOverviewRuler.deletedForeground": g["red"],
    "editorStickyScroll.background": g["bg0"], "editorStickyScrollHover.background": g["bg1"],
    "editorStickyScroll.shadow": "#00000055",
    "editorWidget.background": g["bg0"], "editorWidget.foreground": g["fg"], "editorWidget.border": g["bg2"],
    "editorSuggestWidget.background": g["bg0"], "editorSuggestWidget.border": g["bg2"],
    "editorSuggestWidget.foreground": g["fg2"], "editorSuggestWidget.selectedBackground": g["bg2"],
    "editorSuggestWidget.selectedForeground": g["fg0"], "editorSuggestWidget.highlightForeground": g["yellow"],
    "editorHoverWidget.background": g["bg0"], "editorHoverWidget.border": g["bg2"],
    "peekView.border": g["bg3"], "peekViewEditor.background": g["bg1"],
    "peekViewResult.background": g["bg0"], "peekViewTitle.background": g["bg0"],
    "peekViewTitleLabel.foreground": g["fg"], "peekViewTitleDescription.foreground": g["fg4"],
    "peekViewEditor.matchHighlightBackground": "#D7992155", "peekViewResult.matchHighlightBackground": "#D7992155",
    "peekViewResult.selectionBackground": g["bg2"], "peekViewResult.fileForeground": g["fg"],
    "peekViewResult.lineForeground": g["fg2"],
    "minimap.background": g["bg0"], "minimap.selectionHighlight": "#689D6A80",
    "minimapSlider.background": "#665C5440",
    "scrollbar.shadow": "#00000000",
    "scrollbarSlider.background": "#665C5480", "scrollbarSlider.hoverBackground": "#7C6F6499",
    "scrollbarSlider.activeBackground": "#7C6F64CC",

    # diff / merge
    "diffEditor.insertedLineBackground": "#98971A20", "diffEditor.removedLineBackground": "#CC241D20",
    "diffEditor.insertedTextBackground": "#98971A40", "diffEditor.removedTextBackground": "#CC241D40",
    "merge.currentHeaderBackground": "#45858860", "merge.currentContentBackground": "#45858820",
    "merge.incomingHeaderBackground": "#689D6A60", "merge.incomingContentBackground": "#689D6A20",

    # inputs / buttons
    "input.background": g["bg1"], "input.foreground": g["fg"], "input.border": g["bg2"],
    "input.placeholderForeground": g["bg4"],
    "inputOption.activeBorder": g["bg4"], "inputOption.activeBackground": "#45858840",
    "inputValidation.errorBackground": "#CC241D30", "inputValidation.errorBorder": g["red"],
    "inputValidation.warningBackground": "#D7992130", "inputValidation.warningBorder": g["yellow"],
    "inputValidation.infoBackground": "#45858830", "inputValidation.infoBorder": g["blue"],
    "dropdown.background": g["bg0"], "dropdown.foreground": g["fg"], "dropdown.border": g["bg2"],
    "button.background": "#45858880", "button.foreground": g["fg"], "button.hoverBackground": "#458588A0",
    "button.secondaryBackground": g["bg2"], "button.secondaryForeground": g["fg"],
    "button.secondaryHoverBackground": g["bg3"],
    "checkbox.background": g["bg1"], "checkbox.border": g["bg2"], "checkbox.foreground": g["fg"],
    "progressBar.background": g["daqua"],
    "quickInput.background": g["bg0"], "quickInput.foreground": g["fg"],
    "quickInputList.focusBackground": g["bg2"], "quickInputList.focusForeground": g["fg0"],
    "pickerGroup.foreground": g["aqua"], "pickerGroup.border": g["bg2"],
    "keybindingLabel.foreground": g["fg2"], "keybindingLabel.background": g["bg1"],
    "keybindingLabel.border": g["bg2"], "keybindingLabel.bottomBorder": g["bg2"],

    # panel / terminal
    "panel.background": g["bg0"], "panel.border": g["bg1"],
    "panelTitle.activeForeground": g["fg"], "panelTitle.inactiveForeground": g["fg4"],
    "panelTitle.activeBorder": g["dorange"],
    "terminal.background": g["bg0"], "terminal.foreground": g["fg"],
    "terminalCursor.foreground": g["fg"], "terminal.selectionBackground": "#689D6A60",
    "terminal.ansiBlack": g["bg1"], "terminal.ansiRed": g["dred"], "terminal.ansiGreen": g["dgreen"],
    "terminal.ansiYellow": g["dyellow"], "terminal.ansiBlue": g["dblue"], "terminal.ansiMagenta": g["dpurple"],
    "terminal.ansiCyan": g["daqua"], "terminal.ansiWhite": g["fg4"],
    "terminal.ansiBrightBlack": g["gray"], "terminal.ansiBrightRed": g["red"],
    "terminal.ansiBrightGreen": g["green"], "terminal.ansiBrightYellow": g["yellow"],
    "terminal.ansiBrightBlue": g["blue"], "terminal.ansiBrightMagenta": g["purple"],
    "terminal.ansiBrightCyan": g["aqua"], "terminal.ansiBrightWhite": g["fg"],

    # status bar
    "statusBar.background": g["bg0"], "statusBar.foreground": g["fg2"], "statusBar.border": g["bg1"],
    "statusBar.noFolderBackground": g["bg0"], "statusBar.noFolderForeground": g["fg2"],
    "statusBar.debuggingBackground": g["dorange"], "statusBar.debuggingForeground": g["bgH"],
    "statusBarItem.hoverBackground": g["bg1"], "statusBarItem.activeBackground": g["bg2"],
    "statusBarItem.remoteBackground": g["dblue"], "statusBarItem.remoteForeground": g["fg0"],
    "statusBarItem.errorBackground": g["dred"], "statusBarItem.errorForeground": g["fg0"],
    "statusBarItem.warningBackground": g["dyellow"], "statusBarItem.warningForeground": g["bgH"],

    # notifications
    "notifications.background": g["bg0"], "notifications.foreground": g["fg"], "notifications.border": g["bg2"],
    "notificationCenterHeader.background": g["bg1"], "notificationCenterHeader.foreground": g["fg"],
    "notificationsErrorIcon.foreground": g["red"], "notificationsWarningIcon.foreground": g["yellow"],
    "notificationsInfoIcon.foreground": g["blue"],

    # git
    "gitDecoration.addedResourceForeground": g["green"], "gitDecoration.untrackedResourceForeground": g["aqua"],
    "gitDecoration.modifiedResourceForeground": g["yellow"], "gitDecoration.deletedResourceForeground": g["red"],
    "gitDecoration.ignoredResourceForeground": g["bg4"], "gitDecoration.conflictingResourceForeground": g["purple"],
    "gitDecoration.submoduleResourceForeground": g["blue"],

    # debug
    "debugToolBar.background": g["bg1"], "debugIcon.breakpointForeground": g["red"],
    "editor.stackFrameHighlightBackground": "#D7992140", "editor.focusedStackFrameHighlightBackground": "#689D6A40",
    "debugTokenExpression.name": d["var"], "debugTokenExpression.value": d["text"],
    "debugTokenExpression.string": d["string"], "debugTokenExpression.number": d["number"],
    "debugTokenExpression.boolean": d["keyword"],

    "welcomePage.background": g["bg0"], "walkThrough.embeddedEditorBackground": g["bg1"],
    "settings.headerForeground": g["fg"], "settings.modifiedItemIndicator": g["dyellow"],
}

def t(name, scope, fg=None, style=None):
    s = {}
    if fg: s["foreground"] = fg
    if style is not None: s["fontStyle"] = style
    return {"name": name, "scope": scope, "settings": s}

tc = [
    {"settings": {"foreground": d["text"], "background": g["bg0"]}},

    # --- общее ---
    t("Comment", ["comment", "punctuation.definition.comment"], d["comment"], ""),
    t("Doc comment", ["comment.block.documentation", "comment.line.double-slash.documentation",
                      "comment.line.triple-slash", "comment.block.documentation punctuation.definition.comment"],
      d["doc"], "italic"),
    t("Doc comment tags", ["storage.type.class.doxygen", "storage.type.class.gtkdoc",
                           "storage.type.class.jsdoc", "comment.block.documentation keyword",
                           "comment.block.documentation storage.type", "keyword.other.doxygen"],
      d["doc"], "italic bold underline"),
    t("Doc comment params", ["variable.parameter.doxygen", "comment.block.documentation variable",
                             "variable.other.jsdoc"], d["doc"], "italic bold"),
    t("String", ["string", "punctuation.definition.string"], d["string"]),
    t("String escape", ["constant.character.escape", "constant.character.escape punctuation"], d["escape"]),
    t("Format placeholder", ["constant.other.placeholder", "constant.character.format.placeholder"], d["escape"]),
    t("Char", ["string.quoted.single.c", "string.quoted.single.cpp"], d["string"]),
    t("Number", ["constant.numeric", "keyword.other.unit.suffix", "keyword.other.suffix.literal"], d["number"]),
    t("Language constants", ["constant.language", "constant.language.boolean", "constant.language.nullptr",
                             "constant.language.null", "variable.language.this", "variable.language.self",
                             "variable.language"], d["keyword"]),
    t("Keyword", ["keyword", "keyword.control", "keyword.other", "storage.type", "storage.modifier",
                  "keyword.operator.new", "keyword.operator.delete", "keyword.operator.sizeof",
                  "keyword.operator.alignof", "keyword.operator.alignas", "keyword.operator.typeid",
                  "keyword.operator.noexcept", "keyword.operator.cast", "keyword.operator.wordlike",
                  "keyword.operator.expression", "keyword.operator.co_await",
                  "storage.type.primitive", "storage.type.built-in", "support.type.primitive",
                  "storage.type.template", "storage.type.class", "storage.type.struct",
                  "storage.type.enum", "storage.type.union", "storage.type.namespace",
                  "storage.type.modifier.access", "storage.modifier.specifier",
                  "keyword.other.using", "keyword.other.typedef", "keyword.other.operator",
                  "keyword.other.static_assert", "keyword.other.default", "keyword.other.delete"],
      d["keyword"]),
    t("Operators", ["keyword.operator", "punctuation.separator.pointer-access",
                    "punctuation.separator.dot-access", "punctuation.separator.namespace.access",
                    "punctuation.separator.scope-resolution", "punctuation.accessor"], d["text"]),
    t("Punctuation", ["punctuation", "meta.brace", "punctuation.section"], d["text"]),
    t("Semicolon / comma", ["punctuation.terminator.statement", "punctuation.separator.delimiter",
                            "punctuation.separator.comma", "punctuation.separator.parameters",
                            "punctuation.separator.parameter", "punctuation.separator.argument",
                            "punctuation.terminator", "punctuation.separator.delimiter.comma"], d["keyword"]),

    # --- препроцессор ---
    t("Preprocessor directive", ["keyword.control.directive", "punctuation.definition.directive",
                                 "keyword.other.preprocessor", "meta.preprocessor keyword.control",
                                 "keyword.control.directive.conditional", "keyword.control.directive.include",
                                 "keyword.control.directive.define", "keyword.control.directive.pragma",
                                 "keyword.control.directive.undef", "keyword.control.directive.line",
                                 "keyword.control.directive.diagnostic"], d["directive"]),
    t("Pragma text", ["entity.other.attribute-name.pragma.preprocessor", "meta.preprocessor.pragma"], d["directive"]),
    t("Macro name", ["entity.name.function.preprocessor", "entity.name.function.macro",
                     "entity.name.macro", "support.macro", "variable.other.macro"], d["macro"]),
    t("Macro params", ["variable.parameter.preprocessor"], d["var"]),
    t("Include path", ["string.quoted.other.lt-gt.include", "meta.preprocessor.include string",
                       "punctuation.definition.string.begin.include", "punctuation.definition.string.end.include"],
      d["string"]),
    t("Attributes", ["support.other.attribute", "entity.other.attribute", "punctuation.section.attribute",
                     "meta.attribute", "storage.type.annotation", "meta.decorator",
                     "entity.name.function.decorator", "punctuation.decorator"], d["directive"]),

    # --- имена ---
    t("Function", ["entity.name.function", "support.function", "entity.name.function.member",
                   "entity.name.function.call", "entity.name.function.definition",
                   "entity.name.function.constructor", "entity.name.function.destructor",
                   "entity.name.operator", "entity.name.function.operator"], d["function"]),
    t("Type", ["entity.name.type", "entity.name.class", "entity.name.struct", "entity.name.union",
               "entity.name.enum", "entity.name.interface", "entity.other.inherited-class",
               "support.class", "support.type", "storage.type.user-defined",
               "entity.name.type.class", "entity.name.type.struct", "entity.name.type.enum",
               "meta.head.struct entity.name.type", "meta.head.class entity.name.type",
               "meta.block.struct entity.name.type", "storage.type.struct.declare",
               "entity.name.type.struct.c", "entity.name.type.struct.cpp"], d["type"]),
    t("Std types", ["support.type.posix-reserved", "support.type.sys-types", "support.type.pthread",
                    "support.type.stdint", "support.type.built-in"], d["type"]),
    t("Namespace", ["entity.name.namespace", "entity.name.scope-resolution",
                    "entity.name.scope-resolution.namespace", "entity.name.type.namespace",
                    "entity.name.module"], d["ns"]),
    t("Template param", ["entity.name.type.template", "storage.type.template.argument",
                         "entity.name.type.parameter", "variable.parameter.type"], d["templ"]),
    t("Typedef / alias", ["entity.name.type.alias", "entity.name.type.typedef"], d["typedef"]),
    t("Variable", ["variable", "variable.other", "variable.parameter", "variable.other.readwrite",
                   "entity.name.variable", "meta.definition.variable", "variable.other.local"], d["var"]),
    t("Field / member", ["variable.other.property", "variable.other.object.property", "variable.other.member",
                         "variable.other.field", "entity.name.variable.field", "entity.name.variable.member",
                         "support.variable.property", "meta.object-literal.key"], d["var"]),
    t("Enum type", ["entity.name.type.enum", "entity.name.enum", "meta.head.enum entity.name.type",
                     "meta.block.enum entity.name.type"], d["macro"]),
    t("Enum member", ["variable.other.enummember", "entity.name.variable.enum-member",
                       "constant.other.enum"], d["macro"]),
    t("Constant / global variable", ["variable.other.constant", "entity.name.constant", "variable.other.global", "variable.global"], d["var"], "italic"),
    t("Label", ["entity.name.label", "entity.name.tag.label"], d["label"]),

    # --- разметка / прочие языки ---
    t("Tag", ["entity.name.tag", "meta.tag"], "#E8BF6A"),
    t("Tag punctuation", ["punctuation.definition.tag"], "#E8BF6A"),
    t("Attribute name", ["entity.other.attribute-name"], "#BABABA"),
    t("CSS property", ["support.type.property-name"], "#BABABA"),
    t("CSS selector", ["entity.other.attribute-name.class.css", "entity.other.attribute-name.id.css",
                       "meta.selector"], "#E8BF6A"),
    t("JSON key", ["support.type.property-name.json", "support.type.property-name.jsonc",
                   "entity.name.tag.yaml", "support.type.property-name.toml", "entity.name.tag.toml"],
      d["field"]),
    t("Regex", ["string.regexp"], "#646695"),
    t("Markdown heading", ["markup.heading", "entity.name.section", "markup.heading punctuation.definition.heading"],
      d["keyword"], "bold"),
    t("Markdown bold", ["markup.bold"], None, "bold"),
    t("Markdown italic", ["markup.italic"], None, "italic"),
    t("Markdown code", ["markup.inline.raw", "markup.fenced_code", "markup.raw"], d["string"]),
    t("Markdown link", ["markup.underline.link", "string.other.link"], "#287BDE"),
    t("Markdown quote", ["markup.quote"], d["doc"], "italic"),
    t("Markdown list", ["punctuation.definition.list.begin.markdown"], d["keyword"]),
    t("Inserted", ["markup.inserted"], g["green"]),
    t("Deleted", ["markup.deleted"], g["red"]),
    t("Changed", ["markup.changed"], g["blue"]),
    t("Invalid", ["invalid", "invalid.illegal"], "#BC3F3C"),
    t("Deprecated", ["invalid.deprecated"], d["text"], "strikethrough"),
]

it = lambda c: {"foreground": c, "italic": True}
sem = {
    # общие токены (Microsoft C/C++ и clangd)
    "namespace": d["ns"], "class": d["type"], "struct": d["type"], "union": d["type"],
    "enum": d["macro"], "interface": d["type"], "type": d["type"], "concept": d["type"],
    "templateType": d["type"], "structure": d["type"], "record": d["type"], "typeParameter": d["templ"], "templateParameter": d["templ"],
    "function": d["function"], "method": d["function"], "templateFunction": d["function"],
    "operatorOverload": d["text"], "memberOperatorOverload": d["text"], "newOperator": d["keyword"],
    "macro": d["macro"],
    "variable": d["var"], "parameter": d["var"], "label": d["label"],
    "variable.local": d["var"], "variable.functionScope": d["var"],
    "variable.global": it(d["var"]), "variable.globalScope": it(d["var"]),
    "variable.fileScope": it(d["var"]), "variable.static": it(d["var"]),
    "variable.classScope": d["var"],
    "property": d["var"], "field": d["var"],
    "property.static": it(d["var"]), "field.static": it(d["var"]),
    "enumMember": d["macro"],
    "comment": d["comment"], "string": d["string"], "number": d["number"],
    "keyword": d["keyword"], "modifier": d["keyword"],
    "operator": d["text"], "bracket": d["text"],
    "*.deprecated": {"strikethrough": True},
    "*.unused": {"foreground": "#808080"},
}

theme = {"$schema": "vscode://schemas/color-theme", "name": "Swamp", "type": "dark",
         "semanticHighlighting": True, "colors": colors, "tokenColors": tc,
         "semanticTokenColors": sem}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "themes", "swamp-color-theme.json")
json.dump(theme, open(out, "w"), indent=2)
print("wrote", os.path.normpath(out), len(colors), "colors,", len(tc), "token rules")
