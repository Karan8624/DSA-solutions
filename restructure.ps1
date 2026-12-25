# restructure.ps1 - reorganises dsa-solutions into topic folders with numbered snake_case names.
# Run from inside the repo:   powershell -ExecutionPolicy Bypass -File .\restructure.ps1
# Nothing is committed. Review with "git status", then commit yourself.

$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

if (-not (Test-Path -LiteralPath ".git")) { throw "Run this from the root of the dsa-solutions repo." }
$dirty = git status --porcelain | Where-Object { $_ -notmatch "restructure\.ps1" }
if ($dirty) {
    Write-Host "Your working tree has uncommitted or untracked changes:" -ForegroundColor Yellow
    $dirty | ForEach-Object { Write-Host "  $_" }
    Write-Host "Commit them first (git add -A; git commit -m 'save before restructure'), then run this again." -ForegroundColor Yellow
    exit 1
}

function Move-Solution([string]$src, [string]$dst) {
    if (-not (Test-Path -LiteralPath $src)) { Write-Warning "Not found, skipped: $src"; return }
    $dir = Split-Path -Parent $dst
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    git mv -- "$src" "$dst"
    if ($LASTEXITCODE -ne 0) { Move-Item -LiteralPath $src -Destination $dst }
}
function Remove-Solution([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return }
    git rm -q -- "$path"
    if ($LASTEXITCODE -ne 0) { Remove-Item -LiteralPath $path -Force }
}

# 1. Non-DSA files: moved OUT of the repo (to a sibling folder), not deleted.
$keep = Join-Path (Split-Path -Parent $PSScriptRoot) "dsa-solutions-moved-out"
New-Item -ItemType Directory -Force -Path $keep | Out-Null

Copy-Item -LiteralPath "arrays/The Pythonified Poker.py" -Destination (Join-Path $keep "The Pythonified Poker.py")
Remove-Solution "arrays/The Pythonified Poker.py"
Copy-Item -LiteralPath "Manhwa chatbot analysis.pdf" -Destination (Join-Path $keep "Manhwa chatbot analysis.pdf")
Remove-Solution "Manhwa chatbot analysis.pdf"
Write-Host "Moved non-DSA files to $keep"

# 2. Duplicates and empty or scratch files
Remove-Solution "arrays/encode.py"
Remove-Solution "arrays/decode.py"
Remove-Solution "arrays/hashmaps/longestConsecutiveSubstring.py"
Remove-Solution "arrays/hashmaps/wordPattern.py"
Remove-Solution "trees/sum equals k.py"
Remove-Solution "backtracking/testing.py"
Remove-Solution "arrays/hashmaps/ransome.oy.txt"
Remove-Solution "arrays/two_pointers/intersecting arrays.py"

# 3. Graphs -> graphs (temporary name first, because Windows ignores letter case)
git mv -- "Graphs" "graphs_tmp"

# 4. Move and rename every solution
Move-Solution "arrays/add binary.py" "bit_manipulation/0067_add_binary.py"
Move-Solution "arrays/bulb switcher -2.py" "math/0672_bulb_switcher_ii.py"
Move-Solution "arrays/encode decode.py" "strings/0271_encode_and_decode_strings.py"
Move-Solution "arrays/longest prefix.py" "strings/0014_longest_common_prefix.py"
Move-Solution "arrays/majority element.py" "arrays_hashing/0169_majority_element.py"
Move-Solution "arrays/minimum avg difference.py" "prefix_sum/2256_minimum_average_difference.py"
Move-Solution "arrays/missing num.py" "math/0268_missing_number.py"
Move-Solution "arrays/plus one.py" "math/0066_plus_one.py"
Move-Solution "arrays/product except self.py" "prefix_sum/0238_product_of_array_except_self.py"
Move-Solution "arrays/reverse_integer.py" "math/0007_reverse_integer.py"
Move-Solution "arrays/valid palindrome.py" "two_pointers/0125_valid_palindrome.py"
Move-Solution "arrays/BFS/Number of islands.py" "graphs/0200_number_of_islands.py"
Move-Solution "arrays/BFS/rotting oranges.py" "graphs/0994_rotting_oranges.py"
Move-Solution "arrays/binary_search/koko eating.py" "binary_search/0875_koko_eating_bananas.py"
Move-Solution "arrays/binary_search/kth largest element.txt" "heaps/0215_kth_largest_element_in_an_array.py"
Move-Solution "arrays/binary_search/median of two sorted arrys.py" "binary_search/0004_median_of_two_sorted_arrays.py"
Move-Solution "arrays/binary_search/MergeI Intervals.py" "intervals/0056_merge_intervals.py"
Move-Solution "arrays/binary_search/minimum_in_a_rotated_list.py" "binary_search/0153_find_minimum_in_rotated_sorted_array.py"
Move-Solution "arrays/binary_search/search insert position.py" "binary_search/0035_search_insert_position.py"
Move-Solution "arrays/binary_search/Search_a_2D_Matrix.py" "binary_search/0074_search_a_2d_matrix.py"
Move-Solution "arrays/binary_search/sqrt.py" "binary_search/0069_sqrt_x.py"
Move-Solution "arrays/hashmaps/contains_duplicate.py" "arrays_hashing/0217_contains_duplicate.py"
Move-Solution "arrays/hashmaps/Group anagrams.py" "arrays_hashing/0049_group_anagrams.py"
Move-Solution "arrays/hashmaps/longest sequece.py" "arrays_hashing/0128_longest_consecutive_sequence.py"
Move-Solution "arrays/hashmaps/ransome.py" "arrays_hashing/0383_ransom_note.py"
Move-Solution "arrays/hashmaps/roman to integer.py" "strings/0013_roman_to_integer.py"
Move-Solution "arrays/hashmaps/sum equals k.py" "prefix_sum/0560_subarray_sum_equals_k.py"
Move-Solution "arrays/hashmaps/Sum_of_distances.py" "prefix_sum/2615_sum_of_distances.py"
Move-Solution "arrays/hashmaps/Top K Frequent Elements.py" "arrays_hashing/0347_top_k_frequent_elements.py"
Move-Solution "arrays/hashmaps/two_sum.py" "arrays_hashing/0001_two_sum.py"
Move-Solution "arrays/hashmaps/Valid sudoku.py" "arrays_hashing/0036_valid_sudoku.py"
Move-Solution "arrays/hashmaps/valid_anagram.py" "arrays_hashing/0242_valid_anagram.py"
Move-Solution "arrays/sliding_window/longest substring without repeating characters..py" "sliding_window/0003_longest_substring_without_repeating_characters.py"
Move-Solution "arrays/sliding_window/minimum window substring.py" "sliding_window/0076_minimum_window_substring.py"
Move-Solution "arrays/two_pointers/3sum.py" "two_pointers/0015_3sum.py"
Move-Solution "arrays/two_pointers/check if string is  aprefix array.py" "strings/1961_check_if_string_is_a_prefix_of_array.py"
Move-Solution "arrays/two_pointers/Find the duplicate number.py" "two_pointers/0287_find_the_duplicate_number.py"
Move-Solution "arrays/two_pointers/first occurence of a string.py" "strings/0028_find_the_index_of_the_first_occurrence_in_a_string.py"
Move-Solution "arrays/two_pointers/length of last word.py" "strings/0058_length_of_last_word.py"
Move-Solution "arrays/two_pointers/Move Zeroes.py" "two_pointers/0283_move_zeroes.py"
Move-Solution "arrays/two_pointers/removing_duplicates.py" "two_pointers/0026_remove_duplicates_from_sorted_array.py"
Move-Solution "arrays/two_pointers/Two Sum II - Input Array Is Sorted.py" "two_pointers/0167_two_sum_ii_input_array_is_sorted.py"
Move-Solution "backtracking/combination sum.py" "backtracking/0039_combination_sum.py"
Move-Solution "backtracking/combinations.py" "backtracking/0077_combinations.py"
Move-Solution "backtracking/generate parentheses.py" "backtracking/0022_generate_parentheses.py"
Move-Solution "backtracking/happy number.py" "math/0202_happy_number.py"
Move-Solution "backtracking/permutaions.py" "backtracking/0046_permutations.py"
Move-Solution "backtracking/range sum query mutable.py" "prefix_sum/0303_range_sum_query_immutable.py"
Move-Solution "backtracking/reverse strings 1.py" "strings/0151_reverse_words_in_a_string.py"
Move-Solution "backtracking/subsets_1.py" "backtracking/0078_subsets.py"
Move-Solution "backtracking/subsets_2.py" "backtracking/0090_subsets_ii.py"
Move-Solution "dynamic_programming/climbing stairs.py" "dynamic_programming/0070_climbing_stairs.py"
Move-Solution "dynamic_programming/coin change 2.py" "dynamic_programming/0518_coin_change_ii.py"
Move-Solution "dynamic_programming/coin change.py" "dynamic_programming/0322_coin_change.py"
Move-Solution "dynamic_programming/counting bits.py" "bit_manipulation/0338_counting_bits.py"
Move-Solution "dynamic_programming/Decode Ways.py" "dynamic_programming/0091_decode_ways.py"
Move-Solution "dynamic_programming/find pivot index.py" "prefix_sum/0724_find_pivot_index.py"
Move-Solution "dynamic_programming/house robber_2.py" "dynamic_programming/0213_house_robber_ii.py"
Move-Solution "dynamic_programming/house robber.py" "dynamic_programming/0198_house_robber.py"
Move-Solution "dynamic_programming/Longest Arithmetic Sequence After Changing At Most One Element.py" "dynamic_programming/3872_longest_arithmetic_sequence_after_changing_at_most_one_element.py"
Move-Solution "dynamic_programming/longest common subsequence.py" "dynamic_programming/1143_longest_common_subsequence.py"
Move-Solution "dynamic_programming/longest increasing subarray with 1 replacement.py" "dynamic_programming/3738_longest_non_decreasing_subarray_after_replacing_at_most_one_element.py"
Move-Solution "dynamic_programming/longest palindromic substring.py" "dynamic_programming/0005_longest_palindromic_substring.py"
Move-Solution "dynamic_programming/maximum subarray.py" "dynamic_programming/0053_maximum_subarray.py"
Move-Solution "dynamic_programming/non_overlapping_intervals.py" "intervals/0435_non_overlapping_intervals.py"
Move-Solution "dynamic_programming/Palindromic Substrings.py" "dynamic_programming/0647_palindromic_substrings.py"
Move-Solution "dynamic_programming/partition-equal-subset-sum.py" "dynamic_programming/0416_partition_equal_subset_sum.py"
Move-Solution "dynamic_programming/Target Sum.py" "dynamic_programming/0494_target_sum.py"
Move-Solution "dynamic_programming/Total appeal of string.py" "dynamic_programming/2262_total_appeal_of_a_string.py"
Move-Solution "dynamic_programming/unique_paths.py" "dynamic_programming/0062_unique_paths.py"
Move-Solution "dynamic_programming/valid parenthesis path.py" "dynamic_programming/2267_check_if_there_is_a_valid_parentheses_string_path.py"
Move-Solution "dynamic_programming/WordBreak.py" "dynamic_programming/0139_word_break.py"
Move-Solution "graphs_tmp/course_schedule_2.py" "graphs/0210_course_schedule_ii.py"
Move-Solution "graphs_tmp/course_schedule.py" "graphs/0207_course_schedule.py"
Move-Solution "graphs_tmp/network delay time.py" "graphs/0743_network_delay_time.py"
Move-Solution "graphs_tmp/number of provinces.py" "graphs/0547_number_of_provinces.py"
Move-Solution "graphs_tmp/redundant graphs.py" "graphs/0684_redundant_connection.py"
Move-Solution "greedy/deleted numbers.py" "arrays_hashing/0448_find_all_numbers_disappeared_in_an_array.py"
Move-Solution "greedy/Gas station.py" "greedy/0134_gas_station.py"
Move-Solution "greedy/jump game 2.py" "greedy/0045_jump_game_ii.py"
Move-Solution "greedy/jump game.py" "greedy/0055_jump_game.py"
Move-Solution "greedy/Minimum Deletions for At Most K Distinct Characters.py" "greedy/3545_minimum_deletions_for_at_most_k_distinct_characters.py"
Move-Solution "greedy/Minimum Number of Food Buckets to Feed the Hamsters.py" "greedy/2086_minimum_number_of_food_buckets_to_feed_the_hamsters.py"
Move-Solution "greedy/Partition Labels.py" "greedy/0763_partition_labels.py"
Move-Solution "greedy/word pattern.py" "arrays_hashing/0290_word_pattern.py"
Move-Solution "heaps/kth largest element.py" "heaps/0703_kth_largest_element_in_a_stream.py"
Move-Solution "heaps/last stone weight.py" "heaps/1046_last_stone_weight.py"
Move-Solution "linked_lists/Linked List Cycle.py" "linked_lists/0141_linked_list_cycle.py"
Move-Solution "linked_lists/merge two sorted lists.py" "linked_lists/0021_merge_two_sorted_lists.py"
Move-Solution "linked_lists/odd even.py" "linked_lists/0328_odd_even_linked_list.py"
Move-Solution "linked_lists/partition list.py" "linked_lists/0086_partition_list.py"
Move-Solution "linked_lists/split linked lists.py" "linked_lists/0725_split_linked_list_in_parts.py"
Move-Solution "stack/car fleet.py" "stack/0853_car_fleet.py"
Move-Solution "stack/Daily_tempreratures.py" "stack/0739_daily_temperatures.py"
Move-Solution "stack/maximum depth of parentheses.py" "stack/1614_maximum_nesting_depth_of_the_parentheses.py"
Move-Solution "stack/Minstack.py" "stack/0155_min_stack.py"
Move-Solution "stack/next greater element 1.py" "stack/0496_next_greater_element_i.py"
Move-Solution "stack/reverse polish notation.py" "stack/0150_evaluate_reverse_polish_notation.py"
Move-Solution "stack/Reverse Substrings Between Each Pair of Parentheses.py" "stack/1190_reverse_substrings_between_each_pair_of_parentheses.py"
Move-Solution "stack/sum of sub array ranges.py" "stack/2104_sum_of_subarray_ranges.py"
Move-Solution "stack/valid parentheses.py" "stack/0020_valid_parentheses.py"
Move-Solution "trees/BalancedTree.py" "trees/0110_balanced_binary_tree.py"
Move-Solution "trees/daimeterOfTree.py" "trees/0543_diameter_of_binary_tree.py"
Move-Solution "trees/deepest_node_binarytree.py" "trees/0104_maximum_depth_of_binary_tree.py"
Move-Solution "trees/invert_binaryTree.py" "trees/0226_invert_binary_tree.py"
Move-Solution "trees/pathsum_2.py" "trees/0113_path_sum_ii.py"
Move-Solution "trees/pathsum_3.py" "trees/0437_path_sum_iii.py"
Move-Solution "trees/pathsum.py" "trees/0112_path_sum.py"
Move-Solution "trees/same tree.py" "trees/0100_same_tree.py"
Move-Solution "trees/Subtree.py" "trees/0572_subtree_of_another_tree.py"

# 5. Clean up folders that are now empty
Remove-Item -LiteralPath "graphs_tmp" -Force -ErrorAction SilentlyContinue
# a stray virtual environment that was inside arrays/ (ignored by git, safe to recreate)
if (Test-Path -LiteralPath "arrays\.venv") { Remove-Item -LiteralPath "arrays\.venv" -Recurse -Force }
Get-ChildItem -Directory -Recurse | Where-Object { $_.FullName -notmatch '\\\.(git|venv|vscode|claude)' } |
    Sort-Object { $_.FullName.Length } -Descending |
    Where-Object { -not (Get-ChildItem -LiteralPath $_.FullName -Force) } |
    ForEach-Object { Remove-Item -LiteralPath $_.FullName -Force }

# 6. Placeholder folders for topics you haven't started yet (git can't track empty folders)
foreach ($t in "tries", "union_find") {
    New-Item -ItemType Directory -Force -Path $t | Out-Null
    New-Item -ItemType File -Force -Path (Join-Path $t ".gitkeep") | Out-Null
}

git add -A
Write-Host ""
Write-Host "Done. Review with:  git status" -ForegroundColor Green
Write-Host "Then commit:        git commit -m 'Restructure into topic folders with numbered file names'" -ForegroundColor Green
Write-Host "To undo instead:    git reset --hard HEAD" -ForegroundColor Green
Remove-Item -LiteralPath $PSCommandPath -Force   # this script removes itself
