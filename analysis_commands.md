## Sort the tsv files for comparison

```bash
LC_ALL=C sort -u QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.tsv -o QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv

LC_ALL=C sort -u QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.tsv -o QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv

LC_ALL=C sort -u QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.tsv -o QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv

LC_ALL=C sort -u QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.tsv -o QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv
```

## Number of ortholog pairs

```bash
# Original ortholog prediction pairs
wc -l QfO_2020_04_benchmarking_service_files/{proteinortho,orthofinder,sonicparanoid,orthologer}_QfO_2020_04.tsv

# Unique ortholog pairs
wc -l QfO_2020_04_benchmarking_service_files/{proteinortho,orthofinder,sonicparanoid,orthologer}_QfO_2020_04.sorted.tsv
```

## Pairwise overlap

```bash
LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv | wc -l

LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv | wc -l

LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv | wc -l

LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv | wc -l

LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv | wc -l

LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv | wc -l
```

## Shared ortholog pairs

```bash
LC_ALL=C comm -12 <(LC_ALL=C comm -12 <(LC_ALL=C comm -12 QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv) QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv) QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv | wc -l
```

## Percent similarity

```bash
for pair in "proteinortho orthofinder" "proteinortho sonicparanoid" "proteinortho orthologer" "orthofinder sonicparanoid" "orthofinder orthologer" "sonicparanoid orthologer"
do
    read a b <<< "$pair"
    file1="QfO_2020_04_benchmarking_service_files/${a}_QfO_2020_04.sorted.tsv"
    file2="QfO_2020_04_benchmarking_service_files/${b}_QfO_2020_04.sorted.tsv"
    count1=$(wc -l < "$file1")
    count2=$(wc -l < "$file2")
    shared=$(LC_ALL=C comm -12 "$file1" "$file2" | wc -l)

    awk -v x="$count1" -v y="$count2" -v s="$shared" -v a="$a" -v b="$b" 'BEGIN {
        total=x+y-s
        percent=s/total*100
        printf "%s - %s\nShared pairs: %d\nTotal pairs: %d\nJaccard similarity: %.4f%%\n\n", a,b,s,total,percent
    }'
done
```

## Predictions unique to each tool

```bash
# OrthoFinder
total=$(wc -l < QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv)
unique=$(LC_ALL=C comm -23 QfO_2020_04_benchmarking_service_files/orthofinder_QfO_2020_04.sorted.tsv <(cat QfO_2020_04_benchmarking_service_files/{proteinortho,sonicparanoid,orthologer}_QfO_2020_04.sorted.tsv | LC_ALL=C sort -u) | wc -l)
awk -v u="$unique" -v t="$total" 'BEGIN {printf "OrthoFinder: %d (%.1f%%)\n", u, u/t*100}'

# Proteinortho
total=$(wc -l < QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv)
unique=$(LC_ALL=C comm -23 QfO_2020_04_benchmarking_service_files/proteinortho_QfO_2020_04.sorted.tsv <(cat QfO_2020_04_benchmarking_service_files/{orthofinder,sonicparanoid,orthologer}_QfO_2020_04.sorted.tsv | LC_ALL=C sort -u) | wc -l)
awk -v u="$unique" -v t="$total" 'BEGIN {printf "Proteinortho: %d (%.1f%%)\n", u, u/t*100}'

# SonicParanoid2
total=$(wc -l < QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv)
unique=$(LC_ALL=C comm -23 QfO_2020_04_benchmarking_service_files/sonicparanoid_QfO_2020_04.sorted.tsv <(cat QfO_2020_04_benchmarking_service_files/{proteinortho,orthofinder,orthologer}_QfO_2020_04.sorted.tsv | LC_ALL=C sort -u) | wc -l)
awk -v u="$unique" -v t="$total" 'BEGIN {printf "SonicParanoid2: %d (%.1f%%)\n", u, u/t*100}'

# OrthoLoger
total=$(wc -l < QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv)
unique=$(LC_ALL=C comm -23 QfO_2020_04_benchmarking_service_files/orthologer_QfO_2020_04.sorted.tsv <(cat QfO_2020_04_benchmarking_service_files/{proteinortho,orthofinder,sonicparanoid}_QfO_2020_04.sorted.tsv | LC_ALL=C sort -u) | wc -l)
awk -v u="$unique" -v t="$total" 'BEGIN {printf "OrthoLoger: %d (%.1f%%)\n", u, u/t*100}'
```
