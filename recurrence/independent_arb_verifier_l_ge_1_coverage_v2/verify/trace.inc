// After the native scan joins, observe its actual retained records.
// Validate every index before compressing a contiguous row to one line.
need(NWORK == 1 && ts.size() == size_t(NT + 1) && NT % PN == 0, "trace settings");
need(ts.front().l == 0 && ts.front().h == 0 && ts.back().l == 1 && ts.back().h == 1, "axes");
for (int z = 0; z < NT; ++z) need(ts[z].h < ts[z + 1].l, "turn order");
printf("native %d %d %d %d %d %d %d %d\n", key, bits, DA, DB, NT, PN, NWORK, N);
for (int r = 0; r < N; ++r) {
    const auto& row = rows.at(r);
    need(!row.empty(), "empty row");
    int j = r * DA;
    for (size_t q = 0; q < row.size(); ++q) {
        const double* v = row[q].v;
        need(v[R_ROW] == r && v[R_CELL] == q && v[R_I] == r * DA && v[R_J] == j &&
             v[R_I1] == (r + 1) * DA && v[R_J1] == j + DB && v[R_HH] >= 0, "retained record");
        j += DB;
    }
    const double *a = row.front().v, *b = row.back().v;
    const auto& stop = rejected.at(r);
    need(stop.first == -1 ? j >= R.h * RGRID : (stop.first == j && j < R.h * RGRID &&
         stop.second < 0 && isfinite(stop.second)), "stop location");
    printf("row %d %.0f %.0f %.0f %.0f %zu %d %a %a\n",
           r, a[R_I], b[R_I1], a[R_J], b[R_J1], row.size(), stop.first, b[R_HH], stop.second);
}
