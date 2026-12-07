#ifndef SEMANTIC_H
#define SEMANTIC_H

#include "ast.h"
#include "symtab.h"

int semantic_analyze(ASTNode *program, SymTab *st);

#endif
