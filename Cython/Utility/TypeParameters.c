/////////////// CompileTypeParameters.proto ///////////////

static PyObject *__Pyx_CompileTypeParameters(const char *source, int has_defaults); /*proto*/

/////////////// CompileTypeParameters ///////////////

// CPython creates the type parameters and type aliases from a short generated source.
// This keeps their bounds, constraints, defaults and values lazily evaluated, which
// no public C-API supports.  The source is compiled once, when the module is imported.
static PyObject *__Pyx_CompileTypeParameters(const char *source, int has_defaults) {
#if __PYX_LIMITED_VERSION_HEX < 0x030D0000
    unsigned long runtime_version = __Pyx_get_runtime_version();
    if (unlikely(runtime_version < 0x030C0000)) {
        PyErr_SetString(PyExc_RuntimeError, "Type parameters and type aliases require Python 3.12 or later");
        return NULL;
    }
    if (unlikely(has_defaults && runtime_version < 0x030D0000)) {
        PyErr_SetString(PyExc_RuntimeError, "Type parameter defaults require Python 3.13 or later");
        return NULL;
    }
#else
    CYTHON_UNUSED_VAR(has_defaults);
#endif
    return Py_CompileString(source, "<type parameters>", Py_file_input);
}

/////////////// CreateTypeParameters.proto ///////////////

static PyObject *__Pyx_CreateTypeParameters(PyObject *code, PyObject *evaluators); /*proto*/

/////////////// CreateTypeParameters ///////////////
//@requires: Builtins.c::PyExec

// Runs the code from __Pyx_CompileTypeParameters().  It calls the functions in
// '_pyx_evaluators' and stores what it created in the global '_pyx_result'.
// The lazy evaluators keep the globals alive, so the result must not stay in them.
static PyObject *__Pyx_CreateTypeParameters(PyObject *code, PyObject *evaluators) {
    PyObject *globals = NULL, *locals = NULL, *name = NULL, *result = NULL;
    int found;
    globals = PyDict_New();
    if (unlikely(!globals)) goto bad;
    locals = PyDict_New();
    if (unlikely(!locals)) goto bad;
    if (unlikely(PyDict_SetItem(globals, PYIDENT("_pyx_evaluators"), evaluators) < 0)) goto bad;
    // The '__name__' gives type aliases their '__module__'.
    if (unlikely(__Pyx_PyDict_GetItemRef(NAMED_CGLOBAL(moddict_cname), PYIDENT("__name__"), &name) < 0)) goto bad;
    if (name && unlikely(PyDict_SetItem(globals, PYIDENT("__name__"), name) < 0)) goto bad;
    result = __Pyx_PyExec3(code, globals, locals);
    if (unlikely(!result)) goto bad;
    Py_DECREF(result);
    result = NULL;
    found = __Pyx_PyDict_GetItemRef(globals, PYIDENT("_pyx_result"), &result);
    if (unlikely(found <= 0)) {
        if (found == 0) {
            PyErr_SetObject(PyExc_KeyError, PYIDENT("_pyx_result"));
        }
        goto bad;
    }
    if (unlikely(PyDict_DelItem(globals, PYIDENT("_pyx_result")) < 0)) {
        Py_CLEAR(result);
    }
bad:
    Py_XDECREF(name);
    Py_XDECREF(locals);
    Py_XDECREF(globals);
    return result;
}

/////////////// NewClassDictCell.proto ///////////////

static PyObject *__Pyx_NewClassDictCell(PyObject *class_namespace); /*proto*/

/////////////// NewClassDictCell ///////////////

// The '__classdictcell__' of a class body (PEP 695).
static PyObject *__Pyx_NewClassDictCell(PyObject *class_namespace) {
#if CYTHON_COMPILING_IN_CPYTHON
    return PyCell_New(class_namespace);
#else
    PyObject *types, *cell_type, *cell;
    types = PyImport_ImportModule("types");
    if (unlikely(!types)) return NULL;
    cell_type = PyObject_GetAttrString(types, "CellType");
    Py_DECREF(types);
    if (unlikely(!cell_type)) return NULL;
    cell = PyObject_CallFunctionObjArgs(cell_type, class_namespace, NULL);
    Py_DECREF(cell_type);
    return cell;
#endif
}

/////////////// LookupClassDictCell.proto ///////////////

static PyObject *__Pyx_LookupClassDictCell(PyObject *cell, PyObject *name); /*proto*/

/////////////// LookupClassDictCell ///////////////

// The cell holds the class namespace while the class body runs, and the dict
// of the class after type.__new__() replaced it (PEP 695 '__classdictcell__').
// Returns NULL without an exception if the name is not in it.
static PyObject *__Pyx_LookupClassDictCell(PyObject *cell, PyObject *name) {
    PyObject *result, *class_dict = PyObject_GetAttr(cell, PYIDENT("cell_contents"));
    if (unlikely(!class_dict)) return NULL;
    result = PyObject_GetItem(class_dict, name);
    Py_DECREF(class_dict);
    if (!result && PyErr_ExceptionMatches(PyExc_KeyError)) PyErr_Clear();
    return result;
}

/////////////// GetNameInClassDictCell.proto ///////////////

static PyObject *__Pyx_GetNameInClassDictCell(PyObject *cell, PyObject *name); /*proto*/

/////////////// GetNameInClassDictCell ///////////////
//@requires: LookupClassDictCell
//@requires: ObjectHandling.c::GetModuleGlobalName

static PyObject *__Pyx_GetNameInClassDictCell(PyObject *cell, PyObject *name) {
    PyObject *result = __Pyx_LookupClassDictCell(cell, name);
    if (result || PyErr_Occurred()) return result;
    __Pyx_GetModuleGlobalNameUncached(result, name);
    return result;
}
